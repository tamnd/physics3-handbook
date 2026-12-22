"""S14, Chapter 7, fig:snd-lab-setup. The set-up of lab:snd-band-cart, seen from the side and not to scale: a toy cart
with a phone in a box on top, a rubber band tied to its front, a ruler taped to the cart that sticks out forward
below the band, a hand that keeps the free end of the band at a mark on the ruler, and a cushion against a wall about
1 m ahead. No numbers: a picture of the kit, not a measurement.
"""

from _s14_07a import band, phone

from phb.figlib import figure, style
from phb.figlib import physics as ph

CX, CW, CH = 0.75, 1.0, 0.3     # the middle of the cart, its width and the height of its body
L = 1.0                         # the length of the stretched band in the drawing
XC = 3.75                       # the front of the cushion

ALT = ("A toy cart on a level floor, seen from the side, with a phone lying in an open box on top of it. A rubber "
       "band runs level from the front of the cart to a hand, whose arm comes down from above. A ruler fixed to the "
       "cart sticks out forward just below the band, with a mark under the hand. Further ahead, a cushion stands "
       "on the floor against a wall.")


@figure("s14-07-lab-setup", size=(5.3, 1.5), alt=ALT)
def lab_setup(c):
    ph.ground(c, -0.1, 4.6, 0.0)
    body = ph.cart(c, (CX, 0.0), w=CW, h=CH, color="muted")
    top = body.side("top")
    # the box with the phone in it
    bx0, bx1, by1 = top[0] - 0.3, top[0] + 0.3, top[1] + 0.16
    c.path([(bx0, by1), (bx0, top[1]), (bx1, top[1]), (bx1, by1)], color="ink", width=style.VECTOR, fill="white")
    phone(c, (top[0], top[1] + 0.05), w=0.44, h=0.06)
    c.text((top[0], by1), "phone in a box", pos="above", gap=3)
    # the ruler, taped to the cart, below the band, with its marks every 0.1 in
    hook = body.side("right")
    hx, hy = float(hook[0]), float(hook[1])
    r0, r1, ry0, ry1 = hx - 0.3, hx + L + 0.3, hy - 0.11, hy - 0.06
    c.rounded_rect(r0, ry0, r1, ry1, 0.005, color="ink", width=style.CTRL, fill="white")
    for k in range(int(round((r1 - r0) / 0.1)) + 1):
        x = r0 + 0.1 * k
        c.path([(x, ry1), (x, ry1 - (0.025 if k % 5 else 0.04))], color="ink", width=style.CTRL)
    c.text((r1, (ry0 + ry1) / 2), "ruler", pos="right", gap=3)
    # the mark on the ruler under the free end of the band
    c.path([(hx + L, ry0 - 0.03), (hx + L, ry1 + 0.01)], color="accent", width=1.6)
    c.text((hx + L, ry0 - 0.03), "mark", pos="below", gap=2, color="accent")
    # the hook, the band and the hand
    c.path([(hx, hy), (hx + 0.08, hy)], color="ink", width=style.VECTOR)
    band(c, (hx + 0.08, hy), (hx + L, hy), w=0.03)
    c.text((hx + 0.5, hy + 0.03), "rubber band", pos="above", gap=3, color="accent")
    c.rounded_rect(hx + L - 0.02, hy - 0.06, hx + L + 0.14, hy + 0.07, 0.04, color="ink", width=style.VECTOR,
                   fill="white")
    for dx in (0.0, 0.1):
        c.path([(hx + L + 0.02 + dx, hy + 0.07), (hx + L + 0.45 + dx, hy + 0.95)], color="ink", width=style.VECTOR)
    c.text((hx + L + 0.4, hy + 0.6), "hand", pos="right", gap=4)
    # the cushion against the wall
    c.rounded_rect(XC, 0.0, XC + 0.3, 0.42, 0.06, color="ink", width=style.VECTOR, fill="muted!30")
    ph.wall(c, XC + 0.32, 0.0, 0.95, side="right")
    c.text((XC + 0.28, 0.42), "cushion", pos="above left", gap=3)
