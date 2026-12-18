"""M1, Chapter 1, fig:offset-drift. The position error 0.5 da t^2 of a twice-integrated record with an offset da.

The offsets are 0.01, 0.05 and 0.10 m/s^2; after 10 s the errors are 0.5, 2.5 and 5.0 m. The moving version
(interactive=offset-drift) lets the reader set the offset and the noise.
"""

from _m1_01 import Frame

from phb.figlib import WIDE, figure

OFFSETS = [(0.01, "0.01", "series1"), (0.05, "0.05", "series2"), (0.10, "0.10", "series3")]
assert [0.5 * d * 100 for d, _, _ in OFFSETS] == [0.5, 2.5, 5.0]

ALT = ("A graph of the position error in metres against time from 0 to 10 seconds. Three parabolas start at zero. "
       "For an offset of 0.01 metres per second squared the error reaches 0.5 metres at 10 seconds, for 0.05 it "
       "reaches 2.5 metres and for 0.10 it reaches 5 metres.")


@figure("m1-01-offset-drift", size=(WIDE, 2.5), alt=ALT)
def drift(c):
    f = Frame(c, (0, 10.5), (0, 5.6), (0, 0, 8.0, 4.4))
    f.axes(ylabel="\\delta x\\,(\\mathrm{m})", xticks=[2, 4, 6, 8, 10], yticks=[1, 2, 3, 4, 5])
    for d, s, col in OFFSETS:
        c.curve(f.fn(lambda t: 0.5 * d * t * t, 0, 10), color=col)
        c.label(f(10, 0.5 * d * 100), f"\\delta a = {s}\\,\\mathrm{{m/s^2}}", pos="right", size="footnotesize",
                color=col)
