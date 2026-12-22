"""F2, Chapter 7, fig:cov-exr-tare (exr:cov-tare). Three readings of one balance, side by side: the empty dish, the
dish with sample A, and the dish with sample B, each with its reading in grams on the display: 85.20 g, 135.64 g and
120.07 g (_f2_07: EZ, EGA, EGB). The masses of the samples are not printed; the assert checks the readings.
"""

from _f2_07 import EGA, EGB, EZ

from phb.figlib import WIDE, figure, style, tint

READ = [f"{v:.2f}" for v in (EZ, EGA, EGB)]
assert READ == ["85.20", "135.64", "120.07"]

ALT = ("Three drawings of one balance side by side, each a flat body with a pan on top and a display on its front. "
       "On the left the pan holds an empty dish, and the display reads 85.20 g. In the middle the dish holds a "
       "sample labelled A, and the display reads 135.64 g. On the right the dish holds a sample labelled B, and the "
       "display reads 120.07 g.")


def balance(c, x, reading, sample):
    c.rounded_rect(x, 0.0, x + 1.25, 0.42, 0.05, color="ink", width=style.CURVE, fill="light")
    c.rounded_rect(x + 0.15, 0.08, x + 1.1, 0.34, 0.02, color="ink", width=style.CTRL, fill="white")
    c.label((x + 0.625, 0.21), rf"{reading}\,\mathrm{{g}}", pos="center")
    c.polygon([(x + 0.15, 0.42), (x + 1.1, 0.42), (x + 1.1, 0.47), (x + 0.15, 0.47)], color="ink", width=style.CTRL,
              fill="muted")
    c.polygon([(x + 0.25, 0.47), (x + 1.0, 0.47), (x + 0.92, 0.6), (x + 0.33, 0.6)], color="ink", width=style.CTRL,
              fill=tint("muted", 0.85))
    if sample:
        c.polygon([(x + 0.43, 0.6), (x + 0.82, 0.6), (x + 0.75, 0.82), (x + 0.5, 0.82)], color="ink",
                  width=style.CTRL, fill=tint("series2", 0.5))
        c.label((x + 0.625, 0.82), sample, pos="above", gap=3)


@figure("f2-07-exr-tare", size=(WIDE, 1.5), alt=ALT)
def exr_tare(c):
    for k, (r, s) in enumerate(zip(READ, (None, r"\mathrm{A}", r"\mathrm{B}"))):
        balance(c, 1.45 * k, r, s)
