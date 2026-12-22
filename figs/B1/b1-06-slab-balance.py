"""B1, Chapter 6, fig:cok-slab-balance, Section 2 (the energy balance of a thin slab). A thin layer of a slab between
x and x + dx, of area A, drawn as a shaded box in a slab. The flux q(x) enters through the left face and
q(x + dx) leaves through the right face (der:cok-heat-equation)."""

from phb.figlib import figure

ALT = ("A long box seen at a slant, a slab of food. A thin shaded layer is cut out between the positions x and x plus "
       "delta x, marked on an x axis below. Its face has the area A. An arrow q of x enters the layer from the left, "
       "and an arrow q of x plus delta x leaves it on the right.")


@figure("b1-06-slab-balance", size=(3.7, 2.0), alt=ALT)
def slab_balance(c):
    k = (0.45, 0.35)       # the slant of the depth
    h = 1.4

    def box(xa, xb, **kw):
        f = [(xa, 0), (xb, 0), (xb, h), (xa, h)]
        c.polygon(f, **kw)
        c.polyline([(xa, h), (xa + k[0], h + k[1]), (xb + k[0], h + k[1]), (xb, h)], color=kw.get("color", "ink"),
                   width=kw.get("width", 0.8))
        c.polyline([(xb, 0), (xb + k[0], k[1]), (xb + k[0], h + k[1])], color=kw.get("color", "ink"),
                   width=kw.get("width", 0.8))

    box(0, 4.2, color="muted", width=0.6)
    xa, xb = 1.8, 2.4
    c.region([(xa, 0), (xb, 0), (xb, h), (xa, h)], color="accent", k=0.5)
    c.region([(xa, h), (xa + k[0], h + k[1]), (xb + k[0], h + k[1]), (xb, h)], color="accent", k=0.7)
    c.region([(xb, 0), (xb + k[0], k[1]), (xb + k[0], h + k[1]), (xb, h)], color="accent", k=0.3)
    c.polygon([(xa, 0), (xb, 0), (xb, h), (xa, h)], color="ink", width=0.8)
    c.label((xa + 0.12, h - 0.25), "A", pos="right")
    c.arrow((0.45, 0.6), (xa - 0.05, 0.6), color="accent", width=1.2)
    c.label((1.1, 0.6), "q(x)", pos="above", color="accent")
    c.arrow((xb + k[0] + 0.1, 0.6), (3.9, 0.6), color="accent", width=1.2)
    c.label((3.4, 0.6), r"q(x + \Delta x)", pos="above", color="accent")
    c.arrow((0, -0.45), (4.7, -0.45), color="ink", width=0.5)
    c.label((4.7, -0.45), "x", pos="right")
    for x, t in ((xa, "x"), (xb, r"x + \Delta x")):
        c.segment((x, 0), (x, -0.45), color="muted", width=0.4, dash="dashed")
        c.tick((x, -0.45), (0, 1))
    c.label((xa, -0.45), "x", pos="below left")
    c.label((xb, -0.45), r"x + \Delta x", pos="below right")
    c.view(-0.2, 5.0, -1.0, 1.9)
