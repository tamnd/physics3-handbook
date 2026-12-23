"""A1, Chapter 9, fig:die-predict. Three stars on the zero-age main sequence, of 1, 15 and 25 solar masses, drawn as
disks with their radii to scale: 0.88, 4.74 and 6.29 solar radii in the MIST models (data/A1/mist-tracks, choi2016),
each with a question mark for what it leaves.

The program checks the radii against events.csv.
"""

from phb.figlib import FULL, figure, style

from _a1_09 import events

R = {m: 10 ** events(m)["ZAMS"]["log_R"] for m in (1.0, 15.0, 25.0)}
assert [round(R[m], 2) for m in (1.0, 15.0, 25.0)] == [0.88, 4.74, 6.29]
K = 0.16                      # the drawing units per solar radius

ALT = ("Three disks in a row, drawn to scale, for stars on the main sequence. A small disk for a star of 1 solar "
       "mass, a disk about five times wider for 15 solar masses, and one about seven times wider for 25 solar "
       "masses. Under each disk, an arrow points down to a question mark.")


@figure("a1-09-predict", size=(4.25, 2.0), alt=ALT)
def predict(c):
    x = 0.0
    for m, fill in ((1.0, "accent!25"), (15.0, "accent!45"), (25.0, "accent!65")):
        r = R[m] * K
        x += r + 0.55
        c.circle((x, 0), r, color="accent", width=style.VECTOR, fill=fill)
        c.text((x, 1.3), rf"{m:.0f} solar mass" + ("" if m == 1 else "es"), pos="center")
        c.arrow((x, -1.12), (x, -1.62), color="ink", width=style.VECTOR)
        c.text((x, -1.95), "?", pos="center")
        x += r + 0.55
