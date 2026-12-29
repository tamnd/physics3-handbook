"""E3, Chapter 13, fig:lim-water. The absorption of pure water (_e3_13b, _e3_07).

(a) The absorption coefficient alpha_a against the wavelength from 300 to 1200 nm, on a logarithmic scale
(log10 alpha_a is drawn, the ticks carry alpha_a in 1/m). The dots (accent) are the values of Pope and Fry (1997),
380 to 700 nm, every fourth value of their table (10 nm apart); the line is the table of Segelstein (1981) from the
data set refractive-index (extract/water-absorption.csv, 305 to 1200 nm), interpolated in log alpha. Asserted: the
least value of Pope and Fry is 0.0044 /m at 417.5 nm, and 0.0092, 0.34 and 0.624 /m at 450, 650 and 700 nm (in
_e3_13b); Segelstein lies above Pope and Fry at every value below 500 nm, by 8.8 times (nine, rounded) at 417.5 nm
(the most is 9.3 times, at 412.5 nm); they agree within 6 % at 650 and 700 nm.
(b) The share T = exp(-alpha_a z) of white light of equal power left after z = 1, 4 (accent, the pool of the worked
example, 2 m down and up), 10 and 30 m, from 380 to 700 nm with alpha_a of Pope and Fry. Each square is the colour of
the light left (spectrum_rgb of _e3_07, equal-power white, gain 1, so the colour of T = 1 is white): its spectrum is
T(lambda) on 380 to 780 nm in steps of 5 nm, with alpha_a of Pope and Fry to 700 nm and of Segelstein from 705 to
780 nm, where Pope and Fry end (the two agree within 3 % at 700 nm, and the eye sees little there).
Asserted (worked example): z_1/2 = ln 2/alpha_a is 1.11 m at 700 nm and 75 m at 450 nm; after 4 m 0.082 of the red
and 0.964 of the blue are left, twelve times as much blue as red; 0.1 m passes 94 % of the red.
"""

import math

import numpy as np

from _e3_07 import LAMS, hexcol, spectrum_rgb
from _e3_13 import W
from _e3_13b import POPE, SEG, pope_alpha, seg_alpha
from phb.figlib import FILL, figure, style
from phb.figlib import physics as ph

R7, B4 = float(pope_alpha(700)), float(pope_alpha(450))
assert round(math.log(2) / R7, 2) == 1.11 and round(math.log(2) / B4) == 75
assert round(math.exp(-4 * R7), 3) == 0.082 and round(math.exp(-4 * B4), 3) == 0.964
assert round(math.exp(-4 * B4) / math.exp(-4 * R7)) == 12 and round(100 * math.exp(-0.1 * R7)) == 94
RATIO = seg_alpha(POPE[0]) / POPE[1]
assert (RATIO[POPE[0] < 500] > 1).all()
assert round(float(RATIO[POPE[0] == 417.5][0]), 1) == 8.8 and round(float(RATIO.max()), 1) == 9.3
assert float(POPE[0][RATIO.argmax()]) == 412.5
assert all(abs(float(seg_alpha(x) / pope_alpha(x)) - 1) < 0.06 for x in (650, 700))
assert round(100 * (1 - float(seg_alpha(700) / pope_alpha(700)))) == 3
ALPHA = np.where(LAMS <= 700, pope_alpha(LAMS), seg_alpha(LAMS))
ZS = (1, 4, 10, 30)
SQ = {z: hexcol(spectrum_rgb(np.exp(-ALPHA * z))) for z in ZS}
assert SQ[1] != "#FFFFFF"
LAB = {1: (620, "above right"), 4: (650, "above right"), 10: (580, "below left"), 30: (460, "below left")}
BOX = (0.0, 0.0, 2.2, 1.65)

ALT = ("Two graphs about pure water. (a) The absorption coefficient against the wavelength from 300 to 1200 "
       "nanometres, on a logarithmic scale from 0.001 to 1000 per metre. Dots for the measurements of Pope and Fry, "
       "from 380 to 700 nanometres, are lowest, near 0.004 per metre, at about 420 nanometres and rise steeply "
       "beyond 550 nanometres to 0.6 per metre at 700. A line for the older table of Segelstein follows them in the "
       "red but lies well above them in the blue, near 0.04 per metre at 420 nanometres, and goes on rising into "
       "the infrared, with bumps, to above 100 per metre at 1200 nanometres. (b) The share of white light left "
       "against the wavelength from 380 to 700 nanometres, after 1, 4, 10 and 30 metres of water. Each curve is "
       "near 1 in the blue and falls in the red, more for the deeper water. Four squares show the colour of the "
       "light left: a very pale blue after 1 metre, light blue after 4, sky blue after 10 and a deeper, darker blue "
       "after 30 metres.")


@figure("e3-13-water", size=(W(1.0), 2.1), panels=2, share=False, alt=ALT)
def water(a, b):
    f = ph.Frame(a, (300, 1200), (-3, 3), box=BOX)
    f.axes(r"\lambda", r"\alpha_\mathrm{a}\;(\mathrm{m}^{-1})", "nm", xticks=[300, 600, 900, 1200],
           yticks=[-3, -2, -1, 0, 1, 2, 3],
           yticklabels=[r"10^{-3}", r"10^{-2}", r"10^{-1}", "1", "10", r"10^{2}", r"10^{3}"], grid=False,
           over=(0.15, 0.1))
    xs = np.linspace(SEG[0][0], SEG[0][-1], 1200)
    f.curve((xs, np.log10(seg_alpha(xs))), color="ink", width=style.VECTOR)
    for x, y in zip(POPE[0][::4], POPE[1][::4]):
        f.point(float(x), math.log10(float(y)), r=1.3, color="accent")
    a.text(f(560, math.log10(float(pope_alpha(560)))), "Pope and Fry", pos="below right", gap=4)
    a.text(f(900, math.log10(float(seg_alpha(900)))), "Segelstein", pos="below right", gap=4)

    g = ph.Frame(b, (380, 700), (0, 1.05), box=BOX)
    g.axes(r"\lambda", "T", "nm", xticks=[400, 500, 600, 700], yticks=[0, 0.5, 1], grid=False, over=(0.15, 0.1))
    xs = np.linspace(380, 700, 641)
    for z in ZS:
        g.curve((xs, np.exp(-pope_alpha(xs) * z)), color="accent" if z == 4 else "ink",
                width=style.CURVE if z == 4 else style.VECTOR)
        x, pos = LAB[z]
        b.label(g(x, math.exp(-float(pope_alpha(x)) * z)), f"{z}\\ \\mathrm{{m}}", pos=pos, gap=2)
    s = 0.13
    for i, z in enumerate(ZS):
        x0, y0 = g(387, 0.37 - 0.11 * i)
        b.polygon([(x0, y0), (x0 + s, y0), (x0 + s, y0 + s), (x0, y0 + s)], color="ink", width=style.CONSTR,
                  fill=SQ[z], layer=FILL)
        b.label((x0 + s, y0 + s / 2), f"{z}\\ \\mathrm{{m}}", pos="right", gap=3)
