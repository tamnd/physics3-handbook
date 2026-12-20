"""E1, Chapter 5, fig:cap-bound-charge. Two horizontal plates, +sigma above (accent, + signs) and -sigma below (ink,
- signs), with a dielectric slab between them that leaves a small gap to each plate. In the slab, three rows of
seven molecules drawn as short dipoles along the field (down): - end up, + end down. Inside, each + end sits next to
the - end of the molecule below. The top face of the slab carries the uncovered - ends (-sigma_b), the bottom face
the uncovered + ends (+sigma_b). On the right, braces mark the faces."""

from phb.figlib import FULL, figure, tint

ALT = ("Two horizontal plates: the upper one with plus signs, labelled plus sigma, the lower one with minus signs, "
       "labelled minus sigma. Between them a tinted slab holds three rows of small dipoles, each with its minus end "
       "up and its plus end down. Inside the slab each plus end touches the minus end of the dipole below. Along "
       "the top face of the slab a row of minus ends is left over, labelled minus sigma b; along the bottom face a "
       "row of plus ends, labelled plus sigma b.")


def _dipole(c, x, ytop, h):
    """A molecule as a short capsule: the - end on top, the + end below."""
    c.rounded_rect(x - 0.13, ytop - h, x + 0.13, ytop, 0.12, color="muted", width=0.4, fill=tint("muted", 0.95))
    c.label((x, ytop - 0.25 * h), "-", pos="center", gap=0, size="footnotesize", tick=True)
    c.label((x, ytop - 0.75 * h), "+", pos="center", gap=0, color="accent", size="footnotesize", tick=True)


@figure("e1-05-bound-charge", size=(FULL, 2.2), alt=ALT)
def bound_charge(c):
    c.view(-0.7, 7.6, -0.45, 3.05)
    xa, xb, yt, yb = 0.0, 5.6, 2.6, 0.0
    c.segment((xa, yt), (xb, yt), color="accent", width=2.4)
    c.segment((xa, yb), (xb, yb), color="ink", width=2.4)
    for i in range(10):
        x = 0.3 + i * 0.555
        c.label((x, yt), "+", pos="above", color="accent", size="footnotesize", tick=True)
        c.label((x, yb), "-", pos="below", size="footnotesize", tick=True)
    c.label((xa, yt), r"+\sigma", pos="left", color="accent")
    c.label((xa, yb), r"-\sigma", pos="left")
    s0, s1 = 0.25, 2.35     # the faces of the slab
    c.polygon([(xa, s0), (xb, s0), (xb, s1), (xa, s1)], fill=tint("accent", 0.88), color="muted", width=0.5)
    h = (s1 - s0) / 3
    for j in range(3):
        for i in range(7):
            _dipole(c, 0.45 + i * 0.78, s1 - j * h, h)
    c.brace((xb + 0.1, s1), (xb + 0.1, s1 - 0.25 * h), r"-\sigma_\mathrm{b}")
    c.brace((xb + 0.1, s0 + 0.25 * h), (xb + 0.1, s0), r"+\sigma_\mathrm{b}")
