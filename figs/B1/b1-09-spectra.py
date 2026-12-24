"""B1, Chapter 9, fig:mus-spectra, Section 4 (timbre). The spectra of the note A4 on (a) a flute, (b) a clarinet,
(c) a violin and (d) a guitar, from data/B1/instrument-notes (extract/harmonics.csv) through _b1_09: one bar for each
of the first twelve harmonics, up from -60 dB to its level in dB against the strongest harmonic of the note."""

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_09 import HARM, INSTRUMENTS

ALT = ("Four bar charts, one for each instrument: a flute, a clarinet, a violin and a guitar. Each has bars for the "
       "harmonics 1 to 12, with the level in decibels from minus 60 to 0 on the vertical axis. The flute has its "
       "tallest bar at harmonic 2, with harmonics 1 and 3 close to it, and the bars from harmonic 4 on are much "
       "shorter. The clarinet starts with its tallest bar at harmonic 1 and the bars fall away towards harmonic 12. "
       "The violin keeps tall bars up to harmonic 7, with tall bars at 5 and 7. The guitar has harmonics 1 and 2 "
       "equal and tallest, harmonics 3 to 5 about 10 dB lower, and the rest lower still.")

FLOOR = -60.0
NAMES = {"flute": "flute", "clarinet": "clarinet", "violin": "violin", "guitar": "guitar"}
assert HARM["violin"][4][2] == -4.3 and HARM["guitar"][1][2] == -0.2


@figure("b1-09-spectra", size=(5.3, 3.5), panels=4, cols=2, share=False, aspect="auto", alt=ALT)
def spectra(*cs):
    for c, name in zip(cs, INSTRUMENTS):
        ph.plot_frame(c, 0, 12.9, FLOOR, 4, x="n", y=r"\text{level}", yunit="dB", xticks=range(1, 13),
                      xticklabels=["1", "", "3", "", "5", "", "7", "", "9", "", "11", ""],
                      yticks=[-60, -40, -20, 0], grid=True)
        for n, _, lv in HARM[name]:
            c.region([(n - 0.32, FLOOR), (n + 0.32, FLOOR), (n + 0.32, lv), (n - 0.32, lv)], color="accent", k=0.3)
        c.caption = NAMES[name]
