"""Q1, Chapter 3, fig:bbr-jacobian. The map lambda = c/nu, with two strips of the same width in frequency, 50 THz,
at 300 THz and at 650 THz. The strip at the low frequency maps to a wide strip of wavelength and the strip at the
high frequency to a narrow one, in the ratio (650/300)^2 nearly.

The program checks the widths of the two strips in wavelength (about 168 nm and 36 nm) and their ratio.
"""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

C = 299792458.0
DNU = 50.0
STRIPS = (300.0, 650.0)


def lam(nu_thz: float) -> float:
    return C / (nu_thz * 1e12) * 1e9


W = [lam(n - DNU / 2) - lam(n + DNU / 2) for n in STRIPS]
assert 167 < W[0] < 168.5 and 35 < W[1] < 36 and 4.6 < W[0] / W[1] < 4.8

ALT = ("A plot of wavelength in nm, from 300 to 1200, against frequency in THz, from 250 to 800, with the falling "
       "curve lambda equals c over nu. Two vertical strips of the same width, 50 THz, stand at 300 and 650 THz. "
       "Horizontal bands carry each strip to the wavelength axis: the strip at 300 THz becomes a band about 168 "
       "nm wide, near 1000 nm, and the strip at 650 THz a band about 36 nm wide, near 460 nm.")


@figure("q1-03-jacobian", size=(WIDE, 2.5), alt=ALT)
def jacobian(c):
    g = ph.Frame(c, (250, 800), (300, 1200), box=(0, 0, 6.0, 3.4))
    g.axes(r"\nu", r"\lambda", "THz", "nm", xticks=[300, 400, 500, 600, 700, 800],
           yticks=[300, 600, 900, 1200], grid=False)
    for n, col in zip(STRIPS, ("series1", "series2")):
        a, b = n - DNU / 2, n + DNU / 2
        c.region([g(a, 300), g(b, 300), g(b, lam(b)), g(a, lam(a))], color=col, k=0.8)
        c.region([g(250, lam(b)), g(b, lam(b)), g(a, lam(a)), g(250, lam(a))], color=col, k=0.8)
    g.curve(lam, 250, 800, color="ink")
    c.label(g(560, lam(560)), r"\lambda = c/\nu", pos="above right", size="small")
