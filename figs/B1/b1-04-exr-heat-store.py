"""B1, Chapter 4, fig:bdy-exr-heat-store, exr:bdy-heat-store. The rise of the temperature of a model cyclist who
makes 633 W of heat (200 W at eta = 0.24), with no loss by convection or radiation, for a body of 70 kg with the
model value c = 3.5 kJ/(kg K) and one temperature for the whole body: 9.30 K/h with no evaporation, 4.65 K/h when
evaporation takes half of the heat. The dashed line is a rise of 2 K, reached at 12.9 min and 25.8 min."""

from phb.figlib import figure
from phb.figlib import physics as ph

P, M, C = 633.0, 70.0, 3500.0
RATE = P * 60 / (M * C)          # K per minute
assert round(RATE * 60, 2) == 9.30 and round(2 / RATE, 1) == 12.9 and round(4 / RATE, 1) == 25.8

ALT = ("A graph of the rise of the temperature of the body in kelvins, from 0 to 5, against the time in minutes, "
       "from 0 to 30. Two straight lines start at the origin. The steeper one, labelled no evaporation, reaches "
       "4.65 kelvins at 30 minutes. The other, labelled half evaporated, reaches 2.3 kelvins at 30 minutes. A "
       "dashed horizontal line at 2 kelvins crosses the steeper line near 13 minutes and the other near 26 "
       "minutes.")


@figure("b1-04-exr-heat-store", size=(4.0, 2.4), aspect="auto", alt=ALT)
def heat_store(c):
    ph.plot_frame(c, 0, 30, 0, 5, x="t", xunit="min", y=r"\Delta T", yunit="K",
                  xticks=[0, 10, 20, 30], yticks=[0, 1, 2, 3, 4, 5])
    c.segment((0, 2), (30, 2), color="muted", width=0.8, dash="dashed")
    c.curve([(0, 0), (30, 30 * RATE)], color="series1")
    c.curve([(0, 0), (30, 15 * RATE)], color="series2")
    c.text((20, 20 * RATE), "no evaporation", pos="above left")
    c.text((30, 15 * RATE), "half evaporated", pos="above left")
