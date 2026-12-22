"""B1, Chapter 2, fig:jmp-exr-landing, for exr:jmp-lab-landing. The excess of the height from the flight time,
g t_f^2/8, over the true height h = v_0^2/(2g), against the drop D of the centre of mass at landing, for the mean
take-off height of the sample record, h = 37.74 cm from the five rows of the table of lab:jmp-phone-jump. The dashed
line is the first-order form D/2. The band is the mean difference of the five jumps of the sample record,
2.14 cm, with its standard uncertainty, 0.33 cm. The asserts check the values that the solution prints."""

import math
import statistics

from phb.figlib import figure
from phb.figlib import physics as ph

G = 9.81
HF = [38.5, 41.3, 37.8, 39.8, 42.0]       # cm, the table of the sample record (simulated readings)
HV = [35.7, 40.0, 35.0, 38.4, 39.6]
DIFF = [a - b for a, b in zip(HF, HV, strict=True)]
MD, UD = statistics.mean(DIFF), statistics.stdev(DIFF) / math.sqrt(5)
H = statistics.mean(HV) / 100
V0 = math.sqrt(2 * G * H)


def excess(d):
    """The excess height in cm for a landing d metres below the take-off height."""
    tf = (V0 + math.sqrt(V0 * V0 + 2 * G * d)) / G
    return 100 * (G * tf * tf / 8 - H)


def drop_for(cm):
    lo, hi = 0.0, 0.2
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if excess(mid) < cm else (lo, mid)
    return lo


assert abs(MD - 2.14) < 5e-3 and abs(UD - 0.33) < 5e-3
assert abs(V0 - 2.721) < 5e-4 and abs(2 * V0 / G - 0.5548) < 5e-5
assert abs(excess(0.02) - 0.99) < 5e-3 and abs(drop_for(MD) - 0.0434) < 5e-4

ALT = ("A graph of the excess height in centimetres, from 0 to 3, against the drop D at landing in centimetres, from "
       "0 to 5. A solid curve rises from 0 almost on a straight line to about 2.5 at 5 centimetres; a dashed line, "
       "D over 2, lies on it. A shaded level band from about 1.8 to 2.5 centimetres marks the mean difference of the "
       "sample record with its uncertainty. The curve enters the band near a drop of 3.7 centimetres and leaves it "
       "at the end of the axis.")


@figure("b1-02-exr-landing", size=(3.8, 2.1), aspect="auto", alt=ALT)
def landing(c):
    ph.plot_frame(c, 0, 5, 0, 3, x="D", xunit="cm", y="\\Delta h", yunit="cm", xticks=[0, 1, 2, 3, 4, 5],
                  yticks=[0, 1, 2, 3])
    c.region([(0, MD - UD), (5, MD - UD), (5, MD + UD), (0, MD + UD)], color="series2")
    c.text((0.2, MD + UD), "sample record", pos="above right", color="series2")
    ds = [5 * k / 100 for k in range(101)]
    c.curve([(d, excess(d / 100)) for d in ds], color="series1")
    c.curve([(0, 0), (5, 2.5)], color="ink", dash="dashed")
    c.label((1.2, 0.6), "D/2", pos="below right")
