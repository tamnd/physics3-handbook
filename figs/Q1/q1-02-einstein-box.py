"""Q1, Chapter 2, fig:fst-einstein-box. Einstein's box (1906): a flash with the energy E crosses a closed box from the
left wall to the right wall; the box recoils to the left and stops when the flash is absorbed, shifted by delta x.
The centre of mass of the whole does not move. The shift is drawn far larger than in fact (about 1e-17 m in the
example of the text)."""

import math

from phb.figlib import FULL, figure, style

ALT = ("Three drawings of a long closed box, one above the other, with a dashed vertical line through the centre of "
       "mass. Top: a flash leaves the left wall, with an arrow E over c to the right, and the box gets an arrow to "
       "the left. Middle: the flash is halfway along the box, and the box has moved a little to the left. Bottom: "
       "the flash is absorbed at the right wall, the box is at rest, shifted to the left by delta x. The dashed line"
       " of the centre of mass stays in the same place in all three drawings.")

W, H = 6.0, 0.8                  # the size of the box in the drawing
DX = 0.36                        # the shift, much exaggerated
ROWS = [(2.4, 0.0, 0.15), (1.2, DX / 2, 0.5), (0.0, DX, 0.97)]   # (y, shift to the left, place of the flash)


def flash(c, x: float, y: float):
    for k in range(8):
        a = 2 * math.pi * k / 8
        c.segment((x + 0.06 * math.cos(a), y + 0.06 * math.sin(a)), (x + 0.16 * math.cos(a), y + 0.16 * math.sin(a)),
                  color="series2", width=style.VECTOR)
    c.circle((x, y), 0.05, color="series2", fill="#FDE68A", width=style.CTRL)


@figure("q1-02-einstein-box", size=(FULL, 2.8), alt=ALT)
def box(c):
    xc = W / 2
    for k, (y, s, f) in enumerate(ROWS):
        x0 = -s
        c.polygon([(x0, y), (x0 + W, y), (x0 + W, y + H), (x0, y + H)], color="ink", fill="#F3F4F6",
                  width=style.VECTOR)
        c.segment((x0, y), (x0, y + H), color="ink", width=2.0)
        c.segment((x0 + W, y), (x0 + W, y + H), color="ink", width=2.0)
        fx = x0 + 0.2 + f * (W - 0.4)
        flash(c, fx, y + H / 2)
        if k < 2:
            c.arrow((fx + 0.25, y + H / 2), (fx + 1.05, y + H / 2), color="series2", width=style.VECTOR,
                    label=r"E/c", pos="above")
            c.arrow((x0 - 0.15, y + H / 2), (x0 - 0.75, y + H / 2), color="series5", width=style.VECTOR)
        c.segment((0.0, y - 0.08), (0.0, y + H + 0.08), color="muted", width=style.CTRL, dash="dotted")
    c.text((-1.1, 2.4 + H / 2), "start", pos="left", size="footnotesize")
    c.text((-1.1, 1.2 + H / 2), "halfway", pos="left", size="footnotesize")
    c.text((-1.1, 0.0 + H / 2), "end", pos="left", size="footnotesize")
    c.segment((xc, -0.35), (xc, 2.4 + H + 0.3), color="muted", width=style.CTRL, dash="dashed")
    c.text((xc, 2.4 + H + 0.3), "centre of mass", pos="above", size="footnotesize", color="muted")
    c.arrow((0.0, -0.2), (-DX, -0.2), color="ink", width=style.CTRL)
    c.label((-DX / 2, -0.2), r"\Delta x", pos="below", size="footnotesize")
