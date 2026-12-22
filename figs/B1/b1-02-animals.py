"""B1, Chapter 2, fig:jmp-animals. The height of the jump of four jumpers against their mass, on a logarithmic axis
of mass. Each height is the rise of the centre of mass from take-off with no air, v0^2/(2g), from a measured take-off
speed v0:
- rabbit flea (Spilopsyllus cuniculus): 0.45 mg (Burrows, J Exp Biol 212 (2009) 2881), v0 = 1.0 m/s
  (Bennet-Clark and Lucey, J Exp Biol 47 (1967) 59); they measured a rise of about 35 mm, less than v0^2/(2g);
- froghopper (Philaenus spumarius): 12.3 mg, mean v0 = 2.8 m/s (Burrows, Nature 424 (2003) 509);
- desert locust (Schistocerca gregaria): v0 = 3.2 m/s and a jump energy of 9 mJ for a male (Bennet-Clark, J Exp Biol
  63 (1975) 53), so a mass of 9 mJ/(v0^2/2) = 1.76 g;
- a person: 70 kg, h = 0.45 m, a model value for a good standing jump.
The dashed line is the model h = w phi/g with w = 50 J/kg and phi = 0.10 (model values), the same at every size.
The asserts check the numbers of the text."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

G = 9.81
H_MODEL = 50 * 0.10 / G
LOCUST = 9e-3 / (3.2 ** 2 / 2)
JUMPERS = [("flea", 0.45e-6, 1.0), ("froghopper", 12.3e-6, 2.8), ("locust", LOCUST, 3.2),
           ("person", 70.0, math.sqrt(2 * G * 0.45))]
H = {n: v * v / (2 * G) for n, _, v in JUMPERS}
assert abs(H_MODEL - 0.510) < 0.001 and abs(LOCUST - 1.76e-3) < 0.01e-3
assert abs(H["flea"] - 0.051) < 0.001 and abs(H["froghopper"] - 0.400) < 0.001 and abs(H["locust"] - 0.522) < 0.001
assert abs(1 - 0.035 / H["flea"] - 0.31) < 0.01                 # the measured rise is about 30 percent below v0^2/(2g)

POS = {"flea": "right", "froghopper": "above", "locust": "above", "person": "below"}

ALT = ("A graph of the jump height in metres, from 0 to 0.8, against the body mass in kilograms on a logarithmic axis "
       "from ten to the minus seven to ten to the three. A dashed level line at 0.51 is the model. Dots: the flea at "
       "0.45 milligrams and 0.05 metres; the froghopper at 12 milligrams and "
       "0.40; the locust at about 2 grams and 0.52; a person at 70 kilograms and 0.45.")


@figure("b1-02-animals", size=(4.6, 2.4), aspect="auto", alt=ALT)
def animals(c):
    ph.plot_frame(c, -7, 3, 0, 0.8, x="m", xunit="kg", y="h", yunit="m", xticks=[-7, -5, -3, -1, 1, 3],
                  xticklabels=["10^{-7}", "10^{-5}", "10^{-3}", "10^{-1}", "10", "10^{3}"],
                  yticks=[0, 0.2, 0.4, 0.6, 0.8])
    c.segment((-7, H_MODEL), (3, H_MODEL), color="series2", dash="dashed")
    c.label((2.2, H_MODEL), r"w\phi/g", pos="above", color="series2")
    for name, m, _ in JUMPERS:
        p = (math.log10(m), H[name])
        c.point(p, color="series1", r=2.4)
        c.text(p, name, pos=POS[name])
