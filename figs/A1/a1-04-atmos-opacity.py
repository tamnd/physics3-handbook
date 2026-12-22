"""A1, Chapter 4, fig:tel-atmos-opacity. How much of the light of each wavelength the air stops before the ground,
from 1 pm to 1 km on a log scale. Schematic, after the figure "Radiation and Earth's Atmosphere" of fraknoi2022
(Figure 5.6) and the edges that sec:emw-spectrum gives.

The air stops all the gamma rays, X-rays and ultraviolet below about 300 nm (ozone, oxygen and nitrogen). It lets
through the optical window, from about 300 nm to about 1 um. In the infrared, water vapour and carbon dioxide absorb
most bands and leave a few narrow windows; from about 25 um to a few tenths of a millimetre the air is opaque at
sea level. It is clear again from about 1 cm to about 20 m, the radio window, and the ionosphere sends longer waves
back. The heights of the bumps in the infrared are not measured values: the curve shows only where the windows are.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

X0, X1 = -13.0, 3.0                       # log10 of the wavelength in metres
# The schematic curve: (log10 lambda, percent blocked).
CURVE = [(X0, 100), (-6.52, 100), (-6.45, 2), (-6.0, 2), (-5.92, 30), (-5.85, 75), (-5.79, 20), (-5.72, 80),
         (-5.66, 25), (-5.57, 95), (-5.47, 30), (-5.38, 95), (-5.32, 45), (-5.2, 98), (-5.1, 35), (-4.96, 30),
         (-4.88, 70), (-4.78, 98), (-4.6, 100), (-3.6, 100), (-3.45, 85), (-3.3, 90), (-3.0, 60), (-2.5, 20),
         (-2.0, 3), (1.2, 3), (1.4, 100), (X1, 100)]
OPTICAL = (-6.52, -6.0)                   # 300 nm to 1 um
RADIO = (-2.0, 1.3)                       # 1 cm to 20 m
BANDS = [(-13.0, "gamma"), (-11.0, "X-ray"), (-8.0, "UV"), (-6.4, ""), (-6.15, "infrared"), (-3.0, "radio")]
assert [x for x, _ in CURVE] == sorted(x for x, _ in CURVE)
assert all(y >= 90 for x, y in CURVE if x < OPTICAL[0]) and all(y <= 3 for x, y in CURVE if RADIO[0] <= x <= 1.2)

ALT = ("A schematic graph of the share of light that the air stops before the ground, from 0 to 100 percent, "
       "against the wavelength on a log scale from 1 picometre to 1 kilometre. Along the top are the bands: gamma "
       "rays, X-rays, ultraviolet, a thin strip of visible light, infrared and radio. The air stops everything "
       "shorter than about 300 nanometres, absorbed by ozone, oxygen and nitrogen. The curve drops to nearly zero "
       "from 300 nanometres to 1 micrometre, the optical window. In the infrared it goes up and down: water vapour "
       "and carbon dioxide block most of it and leave a few narrow windows. It stays at 100 percent up to a few "
       "tenths of a millimetre, falls to nearly zero at 1 centimetre and stays there to about 20 metres, the radio "
       "window. Longer waves are sent back by the ionosphere.")


@figure("a1-04-atmos-opacity", size=(FULL, 2.6), aspect="auto", alt=ALT)
def atmos_opacity(c):
    f = ph.Frame(c, (X0, X1), (0, 100))
    f.axes(r"\lambda", "", "", "", xticks=[-12, -9, -6, -3, 0, 3],
           xticklabels=[r"1\,\mathrm{pm}", r"1\,\mathrm{nm}", r"1\,\mu\mathrm{m}", r"1\,\mathrm{mm}", r"1\,\mathrm{m}",
                        r"1\,\mathrm{km}"], yticks=[0, 50, 100], yticklabels=["0", "50", "100"], grid=False,
           over=(0.6, 0))
    c.text(f(X0, 100) + (0, 9), r"blocked (\%)", pos="above left", gap=0)
    xs, ys = [x for x, _ in CURVE], [y for _, y in CURVE]
    c.region([*f.pts(xs, ys), f(X1, 0), f(X0, 0)], color="muted", k=0.75)
    c.path(f.pts(xs, ys), color="ink", width=style.CTRL)
    # the bands, along the top
    y0 = 108
    c.path([f(X0, y0), f(X1, y0)], color="muted", width=style.CONSTR)
    edges = [x for x, _ in BANDS] + [X1]
    for i, (x, name) in enumerate(BANDS):
        if i > 0:
            c.path([f(x, y0 - 3), f(x, y0 + 3)], color="muted", width=style.CONSTR)
        if name:
            c.text(f((x + edges[i + 1]) / 2, y0), name, pos="above", gap=2)
    c.path(f.pts([-6.4, -6.15], [y0, y0]), color="accent", width=3.0)
    c.text(f(-6.27, y0 + 3), "visible", pos="above", gap=9, color="accent")
    # what stops each band
    for x, y, words in ((-9.5, 55, "ozone, oxygen, nitrogen"), (-4.0, 55, "water vapour, CO$_2$"),
                        (2.2, 55, "ionosphere")):
        c.text(f(x, y), words, pos="center", color="ink", halo=True)
    # the two wide windows, under the tick labels
    for (a, b), name in ((OPTICAL, "optical window"), (RADIO, "radio window")):
        c.brace(f(b, -24), f(a, -24), name, math=False)
    c.text(f(X1, 92), "schematic", pos="left", gap=2, color="mutedtext", halo=True)
