"""F1, Chapter 2, fig:oom-predict. An empty log axis of lengths from 10^-15 m to 10^27 m, with the proton at the left
end and the observable universe at the right end, for the reader to mark a person, an atom, the Earth and the distance
from the Earth to the Sun.
"""

from phb.figlib import WIDE, figure

from _f1_02 import ladder

LO, HI, DEC = -15, 27, 0.088

ALT = ("A horizontal log axis of lengths in metres, with a tick at each power of ten and the numbers 10 to the minus "
       "15, minus 9, minus 3, 3, 9, 15, 21 and 27 below it. A dot at the left end is marked proton, and a dot at the "
       "right end is marked observable universe. The axis between them is empty.")


@figure("f1-02-predict", size=(WIDE, 0.95), alt=ALT)
def predict(c):
    ladder(c, LO, HI, DEC, 6, [(1.7e-15, "proton", 0, None), (8.8e26, "observable universe", 0, None)], unit="m",
           rows=(0.22,))
