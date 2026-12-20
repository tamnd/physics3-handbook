"""M2, Chapter 5, fig:chn-chain. (a) The model mod:chn-chain: N blocks of mass m between two walls, joined by N + 1
springs of constant kappa, a apart at equilibrium, with the displacements y_j from equilibrium. The walls are the
blocks 0 and N + 1, with y_0 = y_{N+1} = 0 (eq:chn-fixed-ends). (b) Block j when y_{j+1} > y_j > y_{j-1}: the right
spring is stretched by y_{j+1} - y_j and pulls to the right; the left spring is stretched by y_j - y_{j-1} and pulls to
the left (eq:chn-chain)."""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("(a) A row of blocks on a floor between two walls, joined by springs: block 1, block 2, a gap with dots, "
       "blocks j minus 1, j and j plus 1, another gap with dots, and block N. Each block has the mass m and each "
       "spring the constant kappa. A double arrow marks the spacing a between two blocks at equilibrium. The left "
       "wall is labelled y 0 equals 0 and the right wall y N plus 1 equals 0. An arrow above block j, from a dotted "
       "line at its place of equilibrium, marks its displacement y j to the right. (b) Block j alone with a spring "
       "on each side. An arrow to the right is labelled kappa times y j plus 1 minus y j, and an arrow to the left "
       "kappa times y j minus y j minus 1.")

W, H = 0.75, 0.5     # a block
SP = 0.72            # a spring at rest


def row(c, names, y=0.0):
    """Walls, blocks and springs: names are the labels of the blocks, None for a gap with dots. Gives the centres."""
    x = 0.0
    ym = y + H / 2
    centres = {}
    ph.wall(c, x, y, y + H + 0.35, side="left")
    for nm in names:
        if nm is None:
            c.path([(x, ym), (x + 0.12, ym)], color="ink", width=0.7)
            c.label((x + 0.45, ym), "\\cdots", pos="center")
            x += 0.9
            c.path([(x - 0.12, ym), (x, ym)], color="ink", width=0.7)
            continue
        ph.spring(c, (x, ym), (x + SP, ym), coils=5, width=0.18)
        x += SP
        ph.block(c, (x + W / 2, ym), W, H, label=nm)
        centres[nm] = x + W / 2
        x += W
    ph.spring(c, (x, ym), (x + SP, ym), coils=5, width=0.18)
    x += SP
    ph.wall(c, x, y, y + H + 0.35, side="right")
    ph.ground(c, 0, x, y)
    return centres, x


@figure("m2-05-chain", size=(FULL, 3.0), panels=2, cols=1, share=True, alt=ALT)
def chain(a, b):
    names = ["1", "2", None, "j - 1", "j", "j + 1", None, "N"]
    cen, xr = row(a, names)
    a.label((0, H + 0.35), "y_0 = 0", pos="above", size="footnotesize")
    a.label((xr, H + 0.35), "y_{N+1} = 0", pos="above", size="footnotesize")
    ph.dimension(a, (cen["1"], -0.05), (cen["2"], -0.05), "a", offset=-0.25)
    a.label(((cen["1"] + cen["2"]) / 2, H / 2 + 0.1), "\\kappa", pos="above")
    a.label((cen["1"], H), "m", pos="above")
    xj = cen["j"]
    a.path([(xj, -0.02), (xj, H + 0.45)], color="muted", width=0.4, dash="dotted")
    a.arrow((xj, H + 0.45), (xj + 0.45, H + 0.45), color="ink", width=0.8, label="y_j", at=0.5, pos="above")
    a.caption = ""

    x0 = 2.2
    b.view(-0.1, xr + 0.1, -0.2, 1.1)
    ym = H / 2
    ph.spring(b, (x0, ym), (x0 + SP, ym), coils=5, width=0.18)
    ph.block(b, (x0 + SP + W / 2, ym), W, H, label="j")
    ph.spring(b, (x0 + SP + W, ym), (x0 + 2 * SP + W + 0.25, ym), coils=5, width=0.18)
    xc = x0 + SP + W / 2
    ph.force(b, (xc + 0.05, H + 0.18), (1.25, 0), label="\\kappa(y_{j+1} - y_j)", pos="above right")
    ph.force(b, (xc - 0.05, H + 0.18), (-0.85, 0), label="\\kappa(y_j - y_{j-1})", pos="above left")
    b.text((x0 - 0.15, ym), "to block $j - 1$", pos="left", size="footnotesize")
    b.text((x0 + 2 * SP + W + 0.4, ym), "to block $j + 1$", pos="right", size="footnotesize")
