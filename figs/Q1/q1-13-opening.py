"""Q1, Chapter 13, fig:sch-opening. Five vials of CdSe quantum dots in the colours in which they glow under an
ultraviolet lamp, with the diameter of the grains and the wavelength of their first absorption peak. The diameters
come from the fit of Yu, Qu, Guo and Peng (2003) to measured grains,
D = 1.6122e-9 L^4 - 2.6575e-6 L^3 + 1.6242e-3 L^2 - 0.4277 L + 41.57 (D in nm, L in nm), at the peaks 470, 520,
560, 590 and 630 nm. The program checks that the fit gives the printed diameters.
"""

from phb.figlib import FULL, figure, style

ALT = ("Five small bottles stand in a row, each filled with a colour: from left to right blue, green, yellow, orange "
       "and red. Under each bottle are two numbers: a diameter, 2.1, 2.6, 3.3, 4.2 and 6.2 nanometres, and a "
       "wavelength, 470, 520, 560, 590 and 630 nanometres. An arrow below the row points to the right and is labelled "
       "larger grains.")


def yu(lam):
    return 1.6122e-9 * lam ** 4 - 2.6575e-6 * lam ** 3 + 1.6242e-3 * lam ** 2 - 0.4277 * lam + 41.57


PEAKS = (470, 520, 560, 590, 630)
DIAMS = ("2.1", "2.6", "3.3", "4.2", "6.2")
COLOURS = ("#1f9fe0", "#3fbf4f", "#e3d22a", "#f39a26", "#e0382b")
for lam, d in zip(PEAKS, DIAMS, strict=True):
    assert f"{yu(lam):.1f}" == d, (lam, yu(lam))
assert all(yu(a) < yu(b) for a, b in zip(PEAKS, PEAKS[1:]))

W, H, STEP = 0.62, 1.3, 1.25


@figure("q1-13-opening", size=(FULL, 2.2), alt=ALT)
def opening(c):
    for i, (col, d, lam) in enumerate(zip(COLOURS, DIAMS, PEAKS, strict=True)):
        x = 1.6 + i * STEP
        c.rounded_rect(x - W / 2, 0, x + W / 2, H, 0.1, color="ink", width=style.VECTOR, fill=col)
        c.path([(x - W / 2 + 0.06, H), (x + W / 2 - 0.06, H), (x + W / 2 - 0.06, H + 0.28),
                (x - W / 2 + 0.06, H + 0.28)], color="ink", width=style.VECTOR, closed=True, fill="muted")
        c.text((x, -0.25), f"{d} nm", pos="center", size="footnotesize")
        c.text((x, -0.62), f"{lam} nm", pos="center", size="footnotesize")
    c.text((0.75, -0.25), "diameter", pos="left", size="footnotesize")
    c.text((0.75, -0.62), "peak", pos="left", size="footnotesize")
    c.arrow((1.3, -1.0), (1.6 + 4 * STEP + 0.3, -1.0), color="ink", width=style.VECTOR)
    c.text((1.6 + 2 * STEP, -1.0), "larger grains", pos="below", size="footnotesize", gap=3)
