"""B1, Chapter 10, fig:col-index, Section 3 (each colour bends differently). The refractive index of water at
20 degrees C from 380 to 750 nm, from data/E3/refractive-index (the formula of Daimon and Masumura 2007) through
_b1_10.n_water, with points at 400 nm (1.3436), 589.3 nm (1.3333) and 700 nm (1.3305)."""

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_10 import n_water

ALT = ("A graph of the refractive index of water, from 1.328 to 1.346, against the wavelength from 380 to 750 "
       "nanometres. A smooth curve falls steeply at the left and more slowly at the right. Three dots on it are "
       "labelled violet at 400 nanometres and 1.3436, yellow at 589 and 1.3333, and red at 700 and 1.3305.")

assert abs(n_water(400) - 1.3436) < 5e-5 and abs(n_water(589.3) - 1.3333) < 5e-5 and abs(n_water(700) - 1.3305) < 5e-5


@figure("b1-10-index", size=(4.4, 2.6), aspect="auto", alt=ALT)
def index(c):
    ph.plot_frame(c, 380, 770, 1.328, 1.3465, x=r"\lambda", xunit="nm", y="n", xticks=[400, 500, 600, 700],
                  yticks=[1.330, 1.335, 1.340, 1.345], yticklabels=["1.330", "1.335", "1.340", "1.345"], grid=True)
    c.curve([(l, n_water(l)) for l in range(380, 751, 5)], color="accent", width=1.3)
    for lam, word, pos in ((400, "violet, 1.3436", "above right"), (589.3, "yellow, 1.3333", "above right"),
                           (700, "red, 1.3305", "below left")):
        c.point((lam, n_water(lam)))
        c.text((lam, n_water(lam)), word, pos=pos, halo=True)
