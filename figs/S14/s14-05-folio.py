"""S14, Chapter 5, fig:tdm-folio. Galileo's folio 116v redrawn to scale from its numbers, as read by Drake (1973): a
ball leaves a table 828 punti high horizontally after it starts from five heights h on a ramp (300, 600, 800, 828
and 1000 punti), and lands at the distances d = 800, 1172, 1328, 1340 and 1500 punti from the foot of the table.

The numbers come from data/M1/galileo-folio-116v/extract/folio116v.csv through _s14_05b (FOLIO_H, FOLIO_D), which
asserts the five rows. Each path is drawn as the parabola of a horizontal launch, y = 828 (1 - (x/d)^2), from the
edge of the table to the landing point; solid and dashed lines alternate. The dots are the landing points of the
folio. The triangles below the floor are the landing points that d = 800 sqrt(h/300) predicts from the first row
(1131, 1306, 1329 and 1461 punti; FOLIO_PRED), a check of this book, not numbers of the folio.
Scale: 0.0022 in per punto, the same across and down.
"""

from _s14_05b import FOLIO_D, FOLIO_H, FOLIO_PRED, FOLIO_TABLE, folio_path

from phb.figlib import figure, style

K = 0.0022            # in per punto
Y_AXIS = -150         # the scale bar below the floor, in punti

ALT = ("A side view, to scale, of a table on the left, 828 punti high, and the floor to the right. Five curves "
       "start horizontally at the edge of the table and bend down to the floor, solid and dashed in turn, the "
       "shortest landing at 800 punti and the longest at 1500 punti from the foot of the table, with a dot at "
       "each landing point. Two of the dots, near 1330 punti, almost touch. Small triangles just below the floor "
       "mark four predicted landing points, each a little to the left of a dot. A scale below runs from 0 to 1600 "
       "punti. A key names the dots folio and the triangles prediction.")


def tri(c, x, y, s=0.045):
    """A small triangle with its tip up at (x, y), in the drawing."""
    c.polygon([(x, y), (x - s, y - 1.6 * s), (x + s, y - 1.6 * s)], fill="accent", color="ink", width=style.CTRL)


@figure("s14-05-folio", size=(5.1, 2.5), alt=ALT)
def folio(c):
    top = K * FOLIO_TABLE
    c.path([(K * -470, 0.0), (K * 1650, 0.0)], color="ink", width=style.CTRL)
    c.rounded_rect(K * -450, top - 0.06, 0.0, top, 0.01, color="ink", width=style.CTRL, fill="muted!35")
    for x in (K * -420, K * -30):
        c.path([(x, top - 0.06), (x, 0.0)], color="ink", width=1.6)
    xa = K * -340
    c.path([(xa, 0.0), (xa, top - 0.06)], color="ink", width=style.CONSTR, arrow="<->")
    c.text((xa, top / 2), "828 punti", pos="right", gap=3)
    for k, (h, d) in enumerate(zip(FOLIO_H, FOLIO_D)):
        pts = [(K * x, K * y) for x, y in folio_path(h)]
        c.path(pts, color="accent", width=style.VECTOR, dash="solid" if k % 2 == 0 else "dashed")
        c.point((K * d, 0.0), r=2.2)
    for p in FOLIO_PRED[1:]:
        tri(c, K * p, -0.03)
    y = K * Y_AXIS
    c.path([(0.0, y), (K * 1600, y)], color="ink", width=style.AXIS)
    for x in range(0, 1601, 200):
        c.tick((K * x, y), (0, 1), length=3.0 if x % 400 else 5.0)
        if x % 400 == 0:
            c.label((K * x, y), str(x), pos="below", size="footnotesize", gap=3, tick=True)
    c.text((K * 1600, y), "punti", pos="right", gap=5)
    kx, ky = K * 1000, K * 800
    c.point((kx, ky), r=2.2)
    c.text((kx + 0.1, ky), "folio", pos="right", gap=2)
    tri(c, kx, ky - 0.15)
    c.text((kx + 0.1, ky - 0.2), "prediction", pos="right", gap=2)
