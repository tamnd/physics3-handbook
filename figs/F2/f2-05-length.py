"""F2, Chapter 5, fig:bdg-length (ex:bdg-length). The length of the pendulum, L = ell + d.

(a) A sketch, not to scale: the thread of 704 mm from the pivot to the top of the bag, read on a tape to 0.500 mm,
and the distance d = 100 mm to the guessed centre of mass (a cross), with the shaded band of +-10 mm in which the
centre may lie. (b) The two contributions drawn to scale as the sides of a right triangle: 5.774 mm along, 0.500 mm
up. The hypotenuse, u(L) = 5.795 mm, is drawn in the accent colour; below it, two bars compare u(L) with the plain
sum 6.274 mm on the same scale, with a bar of 1 mm for the scale. The asserts check the printed numbers.
"""

import math

from phb.figlib import FULL, figure, style, tint

U_ELL, U_D = 0.500, 10 / math.sqrt(3)
U_L = math.hypot(U_ELL, U_D)
PLAIN = U_ELL + U_D
assert f"{U_D:.3f}" == "5.774" and f"{U_L:.3f}" == "5.795" and f"{PLAIN:.2f}" == "6.27"
assert round(100 * (U_L / U_D - 1), 1) == 0.4 and round(100 * (PLAIN / U_L - 1)) == 8

ALT = ("Two panels. (a) A sketch of a thread hanging from a pivot to the top of a bag that holds a phone. Arrows "
       "beside it mark ell, 704 millimetres, from the pivot to the top of the bag, and d, 100 millimetres, from "
       "there to a cross at the middle of the phone. A shaded band across the phone, plus or minus 10 millimetres "
       "about the cross, shows where the centre of mass may lie. (b) A long thin right triangle with a base of "
       "5.774 and a short upright side of 0.500; its long side is labelled 5.795. Below, two bars from the same "
       "left edge: u of L, 5.795, and the plain sum, 6.274, a little longer. A short bar marks 1 millimetre.")

S = 0.5                  # drawing units per millimetre in panel (b)


@figure("f2-05-length", size=(FULL, 2.3), panels=2, share=False, ratios=(0.8, 1.2), alt=ALT)
def length(a, b):
    a.segment((-0.4, 0), (0.4, 0), color="ink", width=style.CURVE)
    for x in (-0.35, -0.2, -0.05, 0.1, 0.25):
        a.segment((x, 0), (x + 0.07, 0.09), color="muted", width=style.CONSTR)
    top, ph_top, ph_bot = -1.5, -1.6, -2.4
    cen = (ph_top + ph_bot) / 2
    a.segment((0, 0), (0, top), color="ink", width=style.CTRL)
    a.polygon([(-0.24, top), (0.24, top), (0.24, -2.48), (-0.24, -2.48)], color="ink", width=style.CTRL,
              fill=tint("muted", 0.95), dash="dashed")
    a.polygon([(-0.18, ph_top), (0.18, ph_top), (0.18, ph_bot), (-0.18, ph_bot)], color="ink",
              width=style.VECTOR, fill=tint("muted", 0.8))
    a.polygon([(-0.18, cen - 0.14), (0.18, cen - 0.14), (0.18, cen + 0.14), (-0.18, cen + 0.14)],
              color="accent", width=style.CONSTR, fill=tint("accent", 0.6))
    for s in (-1, 1):
        a.segment((-0.06, cen - 0.06 * s), (0.06, cen + 0.06 * s), color="ink", width=style.VECTOR)
    a.arrow((-0.45, 0), (-0.45, top), both=True, color="ink", width=style.VECTOR)
    a.arrow((-0.45, top), (-0.45, cen), both=True, color="ink", width=style.VECTOR)
    a.segment((-0.26, top), (-0.52, top), color="muted", width=style.CONSTR)
    a.segment((-0.2, cen), (-0.52, cen), color="muted", width=style.CONSTR)
    a.label((-0.45, top / 2), r"\ell = 704\ \mathrm{mm}", pos="left", gap=3)
    a.label((-0.45, (top + cen) / 2), r"d = 100\ \mathrm{mm}", pos="left", gap=3)
    a.label((0.18, cen), r"\pm 10\ \mathrm{mm}", pos="right", gap=4, color="accent")
    a.caption = "the two inputs"
    x1, y1 = S * U_D, S * U_ELL
    b.polygon([(0, 0), (x1, 0), (x1, y1)], color="muted", width=style.CTRL, fill=tint("muted", 0.85))
    b.segment((0, 0), (x1, y1), color="accent", width=style.VECTOR)
    b.label((x1 / 2, 0), f"u(d) = {U_D:.3f}", pos="below", gap=3)
    b.label((x1, y1 / 2), f"{U_ELL:.3f}", pos="right", gap=3)
    b.label((x1 / 2, y1 / 2), f"u(L) = {U_L:.3f}", pos="above left", gap=4, color="accent")
    for j, (name, v, col) in enumerate(((f"u(L) = {U_L:.3f}", U_L, "accent"),
                                        (rf"\text{{plain sum}}\ {PLAIN:.3f}", PLAIN, "muted"))):
        y = -0.95 - 0.6 * j
        b.polygon([(0, y - 0.12), (S * v, y - 0.12), (S * v, y + 0.12), (0, y + 0.12)], color=col,
                  width=style.CTRL, fill=tint(col, 0.55))
        b.label((0, y + 0.12), name, pos="above right", gap=3, color="ink")
    b.segment((0, -2.15), (S, -2.15), color="ink", width=style.VECTOR)
    for x in (0, S):
        b.segment((x, -2.21), (x, -2.09), color="ink", width=style.CTRL)
    b.label((S, -2.15), r"1\ \mathrm{mm}", pos="right", gap=3)
    b.caption = "to scale, in mm"
