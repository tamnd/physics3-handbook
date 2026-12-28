"""E2, Chapter 2, fig:sig-opening. Two cables of 5 m and the voltage along each at one moment.

The voltage of a wave along a cable at one moment is cos(2 pi x / lambda), drawn with the wavelength in free space,
as the caption says (in the cable it is shorter by the factor 0.66, which changes nothing here). (a) Sound at 20 kHz:
lambda = c/f = 15 km, so the 5 m cable is 1/3000 of a wavelength and the voltage changes along it by less than
1 - cos(2 pi/3000) = 2e-6 of its amplitude: a flat line. (b) Radio at 100 MHz: lambda = 3.0 m, so the cable holds
5/3 = 1.67 wavelengths, and the voltage changes sign three times along it.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

C0 = 2.998e8
LAM_AUDIO, LAM_RADIO = C0 / 20e3, C0 / 100e6          # m
LENGTH = 5.0                                          # m
assert abs(LAM_AUDIO - 14990) < 1 and abs(LAM_RADIO - 2.998) < 1e-3
assert abs(LENGTH / LAM_RADIO - 1.668) < 1e-3 and 1 - math.cos(2 * math.pi * LENGTH / LAM_AUDIO) < 1e-5

ALT = ("Two panels, each a cable 5 metres long drawn as two parallel lines, with the voltage along it at one moment "
       "drawn above. In the first, a speaker cable at 20 kilohertz, where the wavelength is 15 kilometres, the "
       "voltage is a flat line: the same at both ends. In the second, an antenna cable at 100 megahertz, where the "
       "wavelength is 3.0 metres, the voltage is a sine that goes through one and two thirds periods along the "
       "cable and changes sign three times.")


def cable(c, f, left: str, right: str):
    """A cable from x = 0 to 5 m, below the plot of the voltage, with the names of what is at its ends."""
    for y in (-1.95, -2.15):
        c.path([f(0, y), f(LENGTH, y)], color="ink", width=1.4)
    for x in (0, LENGTH):
        c.path([f(x, -1.95), f(x, -2.15)], color="ink", width=1.4)
    c.text(f(0, -2.05), left, pos="left", size="footnotesize")
    c.text(f(LENGTH, -2.05), right, pos="right", size="footnotesize")


def panel(c, lam: float, left: str, right: str, name: str, caption: str):
    f = ph.Frame(c, (0, LENGTH), (-1.2, 1.2), box=(0, 0, 2.0, 1.3))
    f.axes("x", "", "m", "", xticks=[0, 1, 2, 3, 4, 5], yticks=[], grid=False)
    c.path([f(0, 0), f(LENGTH, 0)], color="light", width=style.GRID)
    f.curve(lambda x: math.cos(2 * math.pi * x / lam), 0, LENGTH, n=400)
    c.label(f(LENGTH / 2, 1.2), name, pos="above", size="footnotesize")
    cable(c, f, left, right)
    c.caption = caption


@figure("e2-02-opening", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def opening(a, b):
    panel(a, LAM_AUDIO, "amplifier", "speaker", r"20\ \mathrm{kHz},\ \lambda = 15\ \mathrm{km}", "the speaker cable")
    panel(b, LAM_RADIO, "antenna", "radio", r"100\ \mathrm{MHz},\ \lambda = 3.0\ \mathrm{m}", "the antenna cable")
