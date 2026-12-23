"""A1, Chapter 12, fig:bbg-stretch. The redshift of cosmology as stretching: a wave that leaves a galaxy when the
scale factor is a = 1/2 and arrives today, at a = 1.

The marks of the ruler are comoving: they move apart with space, so a length measured on them stays the same while
every length in metres grows in proportion to a. The wave keeps its number of crests between the same marks, so
its wavelength grows with a: lambda_obs / lambda_em = a_obs / a_em, and 1 + z = lambda_obs / lambda_em = 1 / a_em
for light received today (the definition of z and the Robertson-Walker metric, carroll2007, section 29.2). With
a_em = 1/2: 1 + z = 2, z = 1. The program counts the crests of both waves and checks the ratio.
"""

import numpy as np

from phb.figlib import WIDE, figure, style

A_EM, A_OBS = 0.5, 1.0
LAM_EM = 1.0                                  # the wavelength at emission (units of the drawing)
LAM_OBS = LAM_EM * A_OBS / A_EM
N_CRESTS = 4
Z = A_OBS / A_EM - 1
Y_TOP, Y_BOT, AMP = 2.6, 0.0, 0.3


def wave(lam: float, n: int = 400) -> tuple[np.ndarray, np.ndarray]:
    """N_CRESTS wavelengths of a sine wave of wavelength lam from x = 0, starting at a crest's half-way point."""
    x = np.linspace(0, N_CRESTS * lam, n * N_CRESTS + 1)
    return x, AMP * np.sin(2 * np.pi * x / lam)


def crests(y: np.ndarray) -> int:
    return int(np.sum((y[1:-1] > y[:-2]) & (y[1:-1] >= y[2:])))


assert crests(wave(LAM_EM)[1]) == crests(wave(LAM_OBS)[1]) == N_CRESTS
assert LAM_OBS / LAM_EM == 1 / A_EM == 1 + Z and Z == 1

ALT = ("Two rows. Top, emitted when the scale factor was one half: a wave with 4 crests along a ruler with marks "
       "0 to 4 one unit apart. Bottom, received today, when the scale factor is 1: the same ruler stretched to "
       "twice its length, its marks two units apart, and the same 4 crests along it, so the wavelength is twice "
       "as long. Dashed lines join each mark of the top ruler to the same mark of the bottom one. The text reads: "
       "1 plus z equals the observed over the emitted wavelength, equals 1 over a, equals 2.")


@figure("a1-12-stretch", size=(WIDE, 1.9), alt=ALT)
def stretch(c):
    for y0, lam, s in ((Y_TOP, LAM_EM, 1.0), (Y_BOT, LAM_OBS, 2.0)):
        x, y = wave(lam)
        c.curve(np.stack([x, y0 + AMP + 0.15 + y], axis=1), color="accent")
        c.path([(0, y0), (4 * s, y0)], color="ink", width=style.AXIS)
        for k in range(5):
            c.tick((k * s, y0), (0, 1), length=4)
            c.label((k * s, y0), str(k), pos="below", size="footnotesize", gap=2.6, tick=True)
    for k in range(5):
        c.path([(k, Y_TOP - 0.42), (2 * k, Y_BOT + 1.5)], color="muted", width=style.CONSTR, dash="dashed")
    yl = Y_TOP + 2 * AMP + 0.42
    c.arrow((0.25, yl), (1.25, yl), width=style.CTRL, both=True)
    c.label((0.75, yl), r"\lambda_\mathrm{em}", pos="above", gap=1.5)
    yl = Y_BOT + 2 * AMP + 0.42
    c.arrow((4.5, yl), (6.5, yl), width=style.CTRL, both=True)
    c.label((5.5, yl), r"\lambda_\mathrm{obs}", pos="above", gap=1.5)
    c.text((4.6, Y_TOP + AMP + 0.35), r"emitted, $a = 1/2$", pos="right", gap=0)
    c.text((8.3, Y_BOT + AMP + 0.15), r"received, $a = 1$", pos="right", gap=0)
    c.label((4.6, Y_TOP + AMP - 0.15),
            r"1 + z = \lambda_\mathrm{obs}/\lambda_\mathrm{em} = 1/a = 2", pos="right", gap=0)
