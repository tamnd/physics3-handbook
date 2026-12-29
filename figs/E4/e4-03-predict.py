"""E4, Chapter 3, fig:fim-predict. A slab of glass in a capacitor, and a ball of the same glass in a uniform field.

Glass with eps_r = 6. (a) The slab fills the gap of a parallel-plate capacitor, the lower plate positive and the upper
one negative, so the field points up. With the free charge of the plates held fixed, the field of the plates alone
would be E0; the bound charge on the two faces of the slab cancels five sixths of it, and the field in the glass is
E0/6 (four short arrows, a sixth of the length of the arrow E0 of (b)). (b) A ball of the same glass in a uniform
field E0 that points up, drawn as arrows far to the left and right of the ball only, so that the picture does not
show how the field bends near it. The centre of the ball carries a question mark. The picture asks a question, so it
does not show the answer, 3E0/8 (eq:fim-dielectric-sphere, 3/(eps_r + 2)); asserted.
"""

from phb.figlib import WIDE, figure, style, tint

ER = 6.0
assert abs(3 / (ER + 2) - 3 / 8) < 1e-12 and abs(1 / ER - 0.1667) < 1e-4
E0LEN = 1.2                      # the length of the arrow E0 in units of the drawing
GLASS = tint("muted", 0.78)

ALT = ("(a) A capacitor of two horizontal plates, plus signs on the lower plate and minus signs on the upper one, "
       "with a shaded slab of glass that fills the gap, marked epsilon r equals 6. Four short arrows inside the "
       "slab point up and are marked E0 over 6. (b) A shaded ball of the same glass, with long upward arrows "
       "marked E0 to its left and right for the uniform field, and a question mark at the centre of the ball.")


@figure("e4-03-predict", size=(WIDE, 1.85), panels=2, alt=ALT)
def predict(a, b):
    a.view(-1.6, 1.6, -1.25, 1.25)
    b.view(-1.6, 1.6, -1.25, 1.25)
    # (a) the slab in the capacitor
    w, h = 1.35, 0.55
    a.polygon([(-w, -h), (w, -h), (w, h), (-w, h)], fill=GLASS, color=None, layer=0)
    for s in (-1, 1):
        a.segment((-w - 0.1, s * h), (w + 0.1, s * h), color="ink", width=2.0)
    for i in range(7):
        x = -w + (i + 0.5) * 2 * w / 7
        a.label((x, -h), "+", pos="below", color="accent", math=True, gap=1.5)
        a.label((x, h), "-", pos="above", color="ink", math=True, gap=1.5)
    for x in (-1.0, -0.35, 0.35, 1.0):
        a.arrow((x, -E0LEN / ER / 2), (x, E0LEN / ER / 2), color="ink", width=style.VECTOR)
    a.label((0, 0), "E_0/6", pos="center", size="footnotesize", halo=True)
    a.label((0, -0.32), "\\varepsilon_\\mathrm{r} = 6", pos="center", size="footnotesize")
    a.caption = "slab in a capacitor"

    # (b) the ball in a uniform field
    b.circle((0, 0), 0.62, color="ink", width=style.CURVE, fill=GLASS)
    for x in (-1.35, -1.05, 1.05, 1.35):
        b.arrow((x, -E0LEN / 2), (x, E0LEN / 2), color="ink", width=style.VECTOR)
    b.label((-1.2, E0LEN / 2), "E_0", pos="above", size="footnotesize")
    b.label((1.2, E0LEN / 2), "E_0", pos="above", size="footnotesize")
    b.label((0, 0), "?", pos="center", math=False, color="accent", size="Large")
    b.label((0, -0.62), "\\varepsilon_\\mathrm{r} = 6", pos="below", size="footnotesize")
    b.caption = "ball in a uniform field"
