"""M1, Chapter 6, fig:summary-energy-flow (summary). The energy of a body as three boxes: the net work feeds the
kinetic energy K; conservative forces move energy between K and U; friction moves energy from K to E_int, one way."""

from phb.figlib import WIDE, figure, style, tint

ALT = ("Three boxes in a row: potential energy U on the left, kinetic energy K in the middle, internal energy E_int on "
       "the right. An arrow from above, labelled net work, points into K. Two arrows between U and K, one each way, "
       "are labelled conservative forces. One arrow from K to E_int is labelled friction; no arrow comes back.")


def box(c, x, y, w, h, text, sub):
    c.polygon([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)],
              fill=tint("muted", 0.85), color="ink", width=style.VECTOR)
    c.label((x, y + 0.12), text, pos="center", size="normalsize")
    c.text((x, y - 0.2), sub, pos="center", size="scriptsize")


@figure("m1-06-summary-energy-flow", size=(WIDE, 2.4), alt=ALT)
def flow(c):
    W, H = 1.6, 0.8
    box(c, -2.6, 0.0, W, H, "U", "potential energy")
    box(c, 0.0, 0.0, W, H, "K", "kinetic energy")
    box(c, 2.6, 0.0, W, H, r"E_\text{int}", "internal energy")
    c.arrow((0.0, 1.5), (0.0, H / 2 + 0.05), color="accent", width=style.VECTOR)
    c.text((0.0, 1.6), "net work", pos="above", size="footnotesize")
    c.arrow((-W / 2 - 0.05, 0.15), (-2.6 + W / 2 + 0.05, 0.15), color="ink", width=style.VECTOR)
    c.arrow((-2.6 + W / 2 + 0.05, -0.15), (-W / 2 - 0.05, -0.15), color="ink", width=style.VECTOR)
    c.text((-1.3, -0.45), "conservative forces", pos="below", size="footnotesize")
    c.text((-1.3, -0.75), "both ways", pos="below", size="scriptsize")
    c.arrow((W / 2 + 0.05, 0.0), (2.6 - W / 2 - 0.05, 0.0), color="accent", width=style.VECTOR)
    c.text((1.3, -0.45), "friction", pos="below", size="footnotesize")
    c.text((1.3, -0.75), "one way", pos="below", size="scriptsize")
