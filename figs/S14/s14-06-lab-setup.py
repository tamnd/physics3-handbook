"""S14, Chapter 6, fig:fst-lab-setup. The set-up of lab:fst-coasting-cart, seen from above and not to scale: the
surface (carpet, wooden floor or table), the start line of masking tape, the cart and its velocity (open arrow), the
metre stick beside the path, the phone on books about 1.5 m from the path, at right angles to it, with its field of
view (dashed), and the friend at the end of the path who catches the cart.
"""

from _s14_02a import open_arrow

from phb.figlib import figure, style
from phb.figlib import physics as ph

Y = 1.65                      # the path of the cart
X0, X1 = 0.0, 4.0             # the ends of the surface in the drawing
START = 0.75                  # the start line
PHONE = (2.25, 0.3)           # the lens of the phone

ALT = ("A drawing seen from above, not to scale. A long rectangle is the surface, marked carpet, floor or table. Near "
       "its left end a strip of tape across it is marked start line, and close to its right a small cart with four "
       "wheels has an open arrow pointing to the right. A metre stick lies along the far side of the path. Below the "
       "surface a phone on books faces the path, and two dashed lines show the part of the path that it films. A "
       "dimension marked 1.5 m runs from the phone to the path. A circle at the right end of the path is marked "
       "friend.")


@figure("s14-06-lab-setup", size=(5.1, 2.35), alt=ALT)
def lab_setup(c):
    c.rounded_rect(X0, Y - 0.42, X1, Y + 0.5, 0.03, color="ink", width=style.CTRL, fill="muted!15")
    c.text((X1 - 0.3, Y - 0.42), "carpet, floor or table", pos="above left", gap=3)
    c.path([(START, Y - 0.22), (START, Y + 0.22)], color="muted", width=4.0)
    c.text((START, Y + 0.22), "start line", pos="above", gap=2)
    # the cart from above: a body and four wheels
    cx = START + 0.3
    for dx in (-0.12, 0.12):
        for dy in (-0.11, 0.11):
            c.rounded_rect(cx + dx - 0.05, Y + dy - 0.025, cx + dx + 0.05, Y + dy + 0.025, 0.01, color="ink",
                           width=style.CTRL, fill="ink!70")
    c.rounded_rect(cx - 0.18, Y - 0.09, cx + 0.18, Y + 0.09, 0.03, color="ink", width=style.CTRL, fill="accent!60")
    c.text((cx, Y - 0.09), "cart", pos="below", gap=3)
    open_arrow(c, (cx + 0.25, Y), (cx + 0.85, Y), color="ink", w=0.035, head=0.13)
    # the metre stick beside the path
    ms0, ms1, ys = 1.3, 3.3, Y + 0.24
    c.rounded_rect(ms0, ys - 0.03, ms1, ys + 0.03, 0.005, color="ink", width=style.CTRL, fill="white")
    for k in range(1, 10):
        x = ms0 + (ms1 - ms0) * k / 10
        c.path([(x, ys - 0.03), (x, ys)], color="ink", width=style.AXIS)
    c.text(((ms0 + ms1) / 2, ys + 0.03), "metre stick", pos="above", gap=2)
    # the phone on books, and its field of view
    px, py = PHONE
    c.rounded_rect(px - 0.32, py - 0.32, px + 0.32, py - 0.02, 0.012, color="ink", width=style.CTRL, fill="muted!45")
    c.rounded_rect(px - 0.18, py - 0.06, px + 0.18, py, 0.01, color="ink", width=style.CTRL, fill="ink!70")
    c.text((px + 0.32, py - 0.17), "phone on books", pos="right", gap=4)
    for xe in (START + 0.15, 3.75):
        c.path([(px, py), (xe, Y - 0.42)], color="muted", width=style.CONSTR, dash="dashed")
    ph.dimension(c, (3.95, py), (3.95, Y), label=r"1.5\ \mathrm{m}", offset=0.0, color="ink")
    c.path([(px + 0.2, py), (4.0, py)], color="muted", width=style.CONSTR)
    c.path([(3.6, Y), (4.0, Y)], color="muted", width=style.CONSTR)
    # the friend who catches the cart
    c.circle((X1 + 0.45, Y), 0.16, color="ink", width=style.CTRL, fill="white")
    c.text((X1 + 0.45, Y + 0.16), "friend", pos="above", gap=3)
