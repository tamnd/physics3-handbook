"""E2, Chapter 2, fig:sig-lumped-map. The size of a circuit against the highest frequency of its signal, on log axes,
with the line l = lambda/10 = v/(10 f) for v = 2.0e8 m/s, Eq. eq:sig-lumped.

Below the line: the wiring of a house, 30 m at 50 Hz; the speaker cable, 5 m at 20 kHz; the breadboard of the lab,
10 cm at 20 kHz. Above it: the antenna cable, 5 m at 100 MHz; a track of 10 cm with edges of 1 ns, whose sines reach
0.35/1 ns = 350 MHz; an overhead power line of 1000 km at 50 Hz.
"""

import math

from _e2_02 import log_ticks

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

V = 2.0e8                                    # m/s


def limit(lf: float) -> float:
    """log10 of the longest lumped size (m) at log10 f."""
    return math.log10(V / (10 * 10 ** lf))


# name, log10 f, log10 size, where its name goes
PLACES = (("house wiring", math.log10(50), math.log10(30), "right"),
          ("power line", math.log10(50), 6.0, "right"),
          ("speaker cable", math.log10(2e4), math.log10(5), "below"),
          ("breadboard", math.log10(2e4), -1.0, "below"),
          ("antenna cable", 8.0, math.log10(5), "above"),
          ("board track", math.log10(3.5e8), -1.0, "right"))
for name, lf, ll, _ in PLACES:
    below = ll < limit(lf)
    assert below == (name in ("house wiring", "speaker cable", "breadboard")), name
assert abs(limit(math.log10(2e4)) - 3.0) < 1e-9 and limit(1.0) < 6.5 and limit(8.0) < math.log10(5)

ALT = ("A graph with the frequency on a logarithmic axis from 10 hertz to 10 gigahertz and the size of a circuit on a "
       "logarithmic axis from 1 centimetre to 3000 kilometres. A straight line falls from the top left to the bottom "
       "right: the size of a tenth of a wavelength in a cable. The region below it is marked lumped, the region above "
       "it waves. Below the line are the wiring of a house at 50 hertz, the speaker cable at 20 kilohertz and the "
       "breadboard at 20 kilohertz. Above the line are the antenna cable at 100 megahertz, a board track at 350 "
       "megahertz and a power line of 1000 kilometres at 50 hertz.")

NAMES = {1: r"10\ \mathrm{Hz}", 3: r"1\ \mathrm{kHz}", 5: r"100\ \mathrm{kHz}", 7: r"10\ \mathrm{MHz}",
         9: r"1\ \mathrm{GHz}"}


@figure("e2-02-lumped-map", size=(FULL, 2.5), alt=ALT)
def lumped_map(c):
    f = ph.Frame(c, (1, 10), (-2, 6.5), box=(0, 0, 4.1, 2.0))
    f.axes("", r"\ell", "", "", xticks=[], yticks=[-2, 0, 2, 4, 6],
           yticklabels=[r"1\ \mathrm{cm}", r"1\ \mathrm{m}", r"100\ \mathrm{m}", r"10\ \mathrm{km}",
                        r"1000\ \mathrm{km}"], xat=-2)
    log_ticks(c, f, 1, 10, -2, NAMES)
    # the line from the left edge down to the bottom edge, and the region of waves above it in a light fill
    x_end = math.log10(V / (10 * 10 ** -2.0))
    c.path([f(1.0, limit(1.0)), f(1.0, 6.5), f(10.0, 6.5), f(10.0, -2.0), f(x_end, -2.0)],
           color="light", width=0.0, closed=True, fill="light")
    c.path([f(1.0, limit(1.0)), f(x_end, -2.0)], color="accent", width=style.CURVE)
    c.label(f(4.8, limit(4.8)), r"\ell = \lambda/10", pos="above right", size="footnotesize", color="accent")
    c.text(f(2.6, -1.0), "lumped", size="footnotesize")
    c.text(f(8.6, 4.8), "waves", size="footnotesize")
    for name, lf, ll, pos in PLACES:
        f.point(lf, ll, r=1.8)
        if name == "board track":
            # no room beside the point between the line and the edge: the name stands above right, with a leader
            c.path([f(lf, ll), f(9.1, -0.45)], color="ink", width=style.CONSTR)
            c.text(f(9.1, -0.45), name, pos="above", size="footnotesize")
        else:
            c.text(f(lf, ll), name, pos=pos, size="footnotesize")
