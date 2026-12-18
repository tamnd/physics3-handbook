"""M1, Chapter 6, fig:joule-1845 (notes). A drawing of the idea of Joule's paddle-wheel experiment (1845, 1850): two
weights on cords over pulleys turn a vertical axle with paddles in a closed vessel of water; a thermometer reads the
temperature. Drawn from the description, not a copy of Joule's plate."""

from _m1_06 import ground

from phb.figlib import HALF, figure, style, tint

ALT = ("A closed vessel of water with a vertical axle in its middle. Paddles on the axle sit in the water. A drum at "
       "the top of the axle carries two cords that run over two pulleys, one on each side, to two hanging weights m. "
       "Arrows show that the weights fall through the height h. A thermometer goes into the water through the lid.")


@figure("m1-06-joule-1845", size=(HALF, 2.4), alt=ALT)
def joule(c):
    ground(c, -2.4, 2.4, 0.0)
    c.polygon([(-0.9, 0.0), (0.9, 0.0), (0.9, 1.4), (-0.9, 1.4)], color="ink", width=style.VECTOR)
    c.region([(-0.88, 0.02), (0.88, 0.02), (0.88, 1.2), (-0.88, 1.2)], color="light", k=0.8)
    c.segment((0.0, 0.15), (0.0, 2.3), color="ink", width=style.VECTOR)
    for y in (0.35, 0.65, 0.95):
        c.segment((-0.6, y), (0.6, y), color="ink", width=style.CURVE)
    c.polygon([(-0.2, 2.1), (0.2, 2.1), (0.2, 2.35), (-0.2, 2.35)], fill=tint("muted", 0.6), color="ink",
              width=style.VECTOR)
    for sx in (-1, 1):
        px = sx * 1.8
        c.circle((px, 2.35), 0.12, color="ink", width=style.VECTOR)
        c.segment((sx * 0.2, 2.25), (px, 2.47), color="ink", width=style.CONSTR)
        c.segment((px + sx * 0.12, 2.35), (px + sx * 0.12, 1.3), color="ink", width=style.CONSTR)
        wx = px + sx * 0.12
        c.polygon([(wx - 0.15, 1.3), (wx + 0.15, 1.3), (wx + 0.15, 0.95), (wx - 0.15, 0.95)],
                  fill=tint("muted", 0.4), color="ink", width=style.VECTOR)
        c.label((wx, 1.12), "m", pos="center", size="footnotesize")
        c.arrow((wx + sx * 0.3, 1.25), (wx + sx * 0.3, 0.45), color="accent", width=style.VECTOR, label="h",
                pos="right" if sx > 0 else "left", at=0.5)
    c.segment((0.35, 0.5), (0.35, 1.8), color="ink", width=style.VECTOR)
    c.circle((0.35, 0.45), 0.06, color="ink", width=style.CTRL, fill=tint("accent", 0.3))
    c.text((0.4, 1.8), "thermometer", pos="right", size="scriptsize")
    c.text((-0.5, 1.28), "water", pos="center", size="scriptsize")
