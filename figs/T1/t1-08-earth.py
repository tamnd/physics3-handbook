"""T1, Chapter 8, fig:ent-earth. The stream of energy and of heat over temperature through one square metre of the Earth.

The Earth takes in (1 - 0.30) x 1361/4 = 238 W/m^2, averaged over the globe, from a Sun at 5772 K, and sends out the
same as a body at (238/sigma)^(1/4) = 254.6 K. Divided by the temperatures this is 0.041 and 0.94 W/(K m^2). The widths
of the arrows are in proportion within each panel. Asserted: these numbers.
"""

from _t1_08 import SOFT, rect

from phb.figlib import WIDE, figure, style, tint

FLUX = 0.70 * 1361 / 4
TE = (FLUX / 5.670374e-8) ** 0.25
IN, OUT = FLUX / 5772, FLUX / TE
assert round(FLUX) == 238 and round(TE, 1) == 254.6 and round(IN, 2) == 0.04 and round(OUT, 2) == 0.94 and OUT / IN > 20

ALT = ("Two panels, each with a strip of ground at the bottom. In each a broad arrow of sunlight points down to the ground "
       "and an arrow of infrared light points up from it, with widths in proportion to the numbers. (a) Energy: 238 "
       "watts in and 238 watts out, arrows of the same width. (b) Entropy: 0.04 watts per kelvin in, an arrow as "
       "thin as a line, and 0.94 watts per kelvin out, a broad one.")

WMAX = 0.5


def broad(c, x, w, down, fill):
    y0, y1 = 0.25, 1.45
    if w < 0.05:
        c.arrow((x, y1), (x, y0) , color="accent", width=72 * w) if down else None
        return
    h, s = 0.3, w / 2 + 0.1
    pts = [(x - w / 2, y1), (x + w / 2, y1), (x + w / 2, y0 + h), (x + s, y0 + h), (x, y0), (x - s, y0 + h),
           (x - w / 2, y0 + h)]
    if not down:
        pts = [(px, y0 + y1 - py) for px, py in pts]
    c.polygon(pts, fill=fill, color="ink", width=style.CTRL)


def panel(c, wi, wo, ti, to):
    rect(c, 0, 0, 2.0, 0.2, tint("muted", 0.6), width=style.CTRL)
    broad(c, 0.5, wi, True, SOFT)
    broad(c, 1.5, wo, False, SOFT)
    c.label((0.5, 1.47), ti, pos="above", gap=3, size="footnotesize")
    c.label((1.5, 1.47), to, pos="above", gap=3, size="footnotesize")
    c.text((0.5, 1.68), "sunlight", pos="above", gap=3, size="small")
    c.text((1.5, 1.68), "infrared", pos="above", gap=3, size="small")


@figure("t1-08-earth", size=(WIDE, 2.7), panels=2, share=True, alt=ALT)
def earth(a, b):
    panel(a, WMAX, WMAX, r"238\,\mathrm{W}", r"238\,\mathrm{W}")
    panel(b, WMAX * IN / OUT, WMAX, r"0.04\,\mathrm{W/K}", r"0.94\,\mathrm{W/K}")
    a.caption, b.caption = "energy", "entropy"
