"""T1, Chapter 10, fig:fre-exr-weston. The voltage of a cadmium standard cell at rest against the temperature.

Formula 14 of NBS Monograph 84 (Hamer 1965), after Wolff, without its small cubic term: E - E20 = -40.6 x - 0.95 x^2
microvolts with x the temperature above 20 °C. At 25 °C this is -227 microvolts and the slope is -50.1 microvolts per
kelvin.
"""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph


def shift(t):
    x = t - 20
    return -40.6 * x - 0.95 * x * x


SLOPE = -40.6 - 2 * 0.95 * 5
assert round(shift(25)) == -227 and round(SLOPE, 1) == -50.1 and round(shift(0)) == 432 and round(shift(40)) == -1192

ALT = ("A graph of the voltage less its value at 20 degrees Celsius, from minus 1200 to 600 microvolts, against the "
       "temperature from 0 to 40 degrees. The curve starts at 430, passes 0 at 20 degrees and falls ever steeper to "
       "minus 1190 at 40 degrees. A straight line touches it at 25 degrees.")


@figure("t1-10-exr-weston", size=(WIDE, 2.7), alt=ALT)
def weston(c):
    f = ph.Frame(c, (0, 40), (-1200, 600), box=(0, 0, 3.2, 2.1))
    f.axes(r"\theta", r"\mathcal{E} - \mathcal{E}_{20}\ (\mu\mathrm{V})", r"^\circ\mathrm{C}", "",
           xticks=[0, 10, 20, 30, 40], yticks=[-1200, -800, -400, 0, 400], grid=True, over=0.1)
    f.curve(shift, 0, 40, color="accent", width=style.CURVE)
    c.path([f(t, shift(25) + SLOPE * (t - 25)) for t in (10, 40)], color="ink", width=style.VECTOR)
    f.point(25, shift(25), r=2.0, color="accent")
    c.label(f(25, shift(25)), r"25\,^\circ\mathrm{C}", pos="above right", gap=3, size="footnotesize")
