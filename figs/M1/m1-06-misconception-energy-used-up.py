"""M1, Chapter 6, fig:misconception-energy-used-up. A ball dropped from the height h0 on a hard floor rises to 0.7 of
the height before after each bounce (an illustration, not a measurement). At the start and at the top after each of three bounces, bars
give the mechanical energy K + U = m g h and the internal energy E_int of the ball and the floor, as shares of the
energy at the start. Their sum stays 1."""

from _m1_06 import bars, ground

from phb.figlib import FULL, figure, style, tint

R = 0.7
H = [R ** k for k in range(4)]
DATA = [(h, 1 - h) for h in H]
assert all(abs(a + b - 1) < 1e-12 for a, b in DATA)

ALT = ("(a) A ball bounces to the right on a hard floor. Its path is a row of arches, each lower than the one "
       "before. (b) Four pairs of bars, one pair for the top of each bounce. The bar of mechanical energy shrinks "
       "from bounce to bounce, and the bar of internal energy grows by the same amount. A dashed line at the "
       "height of the energy at the start touches the top of each pair when the two bars are stacked: the total "
       "stays the same.")


@figure("m1-06-misconception-energy-used-up", size=(FULL, 2.3), alt=ALT)
def bounce(c):
    ground(c, -0.2, 4.6, 0.0)
    s, r = 2.6, 0.12
    x = 0.0
    pts = []
    for k, h in enumerate(H):
        if k == 0:
            pts += [(x, r + s * h * (1 - i / 30)) for i in range(31)]
        else:
            w = 0.55 + 0.9 * h ** 0.5  # the width of an arch
            pts += [(x + w * (i / 30), r + s * h * (1 - (2 * i / 30 - 1) ** 2)) for i in range(31)]
            c.point((x + w / 2, r + s * h), r=1.2, color="muted")
            x += w
    c.path(pts, color="muted", width=style.CONSTR, dash="dashed")
    c.circle((0.0, r + s), r, color="ink", width=style.VECTOR, fill=tint("series1", 0.4))
    c.text((-0.2, 3.1), "(a)", pos="right")
    scale = 2.6
    for k, (m, e) in enumerate(DATA):
        x0 = 5.4 + 1.0 * k
        c.polygon([(x0, 0), (x0 + 0.5, 0), (x0 + 0.5, scale * m), (x0, scale * m)], fill=tint("series1", 0.35),
                  color="series1", width=style.CTRL)
        if e > 0:
            c.polygon([(x0, scale * m), (x0 + 0.5, scale * m), (x0 + 0.5, scale), (x0, scale)],
                      fill=tint("series3", 0.35), color="series3", width=style.CTRL)
        c.label((x0 + 0.25, 0), "start" if k == 0 else str(k), pos="below", math=False, size="footnotesize")
    c.segment((5.2, 0), (9.1, 0), color="ink", width=style.AXIS)
    c.segment((5.2, scale), (9.1, scale), color="muted", width=style.CONSTR, dash="dashed")
    c.label((5.4 + 0.25, scale * 0.5), r"K + U", pos="center", size="footnotesize")
    c.label((5.4 + 3.25, scale * 0.67), r"E_\text{int}", pos="center", size="footnotesize")
    c.text((7.15, -0.35), "after bounce", pos="below", size="footnotesize")
    c.text((5.0, 3.1), "(b)", pos="right")
