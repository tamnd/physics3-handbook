"""B1, Chapter 9, fig:mus-decay, Section 4 (timbre). The levels of the harmonics 1, 2 and 3 of the guitar note A4
against the time after the pluck, from data/B1/instrument-notes (extract/guitar-envelope.csv) through _b1_09, each
in windows of 0.05 s and in dB against the largest level of the fundamental; -60 dB is the floor of the program, at
the noise of the recording. Drawn to 4 s; the rows after 3.075 s are all at the floor. The numbers of the text and of
exr:mus-decay-data: h1 at -13.9 dB at 0.525 s and -41.7 dB at 2.525 s; the floor first at 1.175 s (h2), 1.275 s (h3)
and 3.075 s (h1)."""

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_09 import ENV

ALT = ("A graph of the level in decibels, from minus 60 to 0, against the time in seconds, from 0 to 4. Three lines "
       "start near 0 dB at the left. The line labelled n = 1 falls by about 14 dB in the first quarter second, "
       "stays level until about 0.7 s, then falls along a nearly straight path to minus 60 dB at about 3.1 s. The "
       "line labelled n = 2 falls fast and reaches minus 60 dB at about 1.2 s. The line labelled n = 3, dashed, "
       "starts lower and reaches minus 60 dB at about 1.3 s. After that the lines run along the bottom at minus 60.")

PTS = [(t, h1, h2, h3) for t, h1, h2, h3 in ENV if t <= 4.0]
assert len(PTS) == 80


@figure("b1-09-decay", size=(4.4, 2.6), aspect="auto", alt=ALT)
def decay(c):
    ph.plot_frame(c, 0, 4.2, -62, 3, x="t", xunit="s", y=r"\text{level}", yunit="dB", xticks=[0, 1, 2, 3, 4],
                  yticks=[-60, -40, -20, 0], grid=True)
    c.curve([(t, h3) for t, _, _, h3 in PTS], color="ink", width=0.8, dash="dashed")
    c.curve([(t, h2) for t, _, h2, _ in PTS], color="ink", width=0.8)
    c.curve([(t, h1) for t, h1, _, _ in PTS], color="accent", width=1.2)
    c.label((2.0, -33.5), "n = 1", pos="above right", halo=True)
    c.label((0.875, -36.5), "n = 2", pos="above right", halo=True)
    c.label((1.025, -50.2), "n = 3", pos="below left", halo=True)
