"""S14, Chapter 1: the data and the shared drawings of the figures of Measuring motion.

The data are printed here with their sources, so that each figure and the text use the same numbers. The made-up and
the simulated readings are marked as such, as the captions and the text say.
"""

import math

from phb.figlib import style

# Usain Bolt, 100 m final of the 2009 World Championships, Berlin: the time from the gun at each 10 m mark, in s.
# Source: Graubner and Nixdorf 2011 (refs/graubner2011.yaml), Table A, in data/S14/berlin-2009-100m/extract/
# splits_10m.csv. The reaction time to the gun was 0.146 s (Table 3). The chapter takes 0.02 s as the uncertainty of
# each split time.
BOLT_X = [0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
BOLT_T = [0.146, 1.88, 2.88, 3.78, 4.64, 5.47, 6.29, 7.10, 7.92, 8.74, 9.58]
BOLT_SIGMA_T = 0.02

# Simulated hand times of one 100 m run by 20 phone stopwatches (03-msr-how-sure, fig:msr-dot-plot), in s.
RUN_TIMES = [14.37, 14.29, 14.41, 14.33, 14.46, 14.35, 14.30, 14.52, 14.38, 14.27,
             14.42, 14.36, 14.31, 14.44, 14.39, 14.34, 14.48, 14.32, 14.40, 14.36]
assert abs(sum(RUN_TIMES) / 20 - 14.375) < 1e-9 and abs(max(RUN_TIMES) - min(RUN_TIMES) - 0.25) < 1e-9

# Made-up positions of a toy car every second (04-msr-graphs), in m, with an uncertainty of 0.05 m.
CAR_T = [1.0, 2.0, 3.0, 4.0]
CAR_X = [0.55, 1.02, 1.58, 2.03]
CAR_X2 = [0.52, 1.03, 1.83, 2.04]     # the second run: the point at 3 s is 0.3 m too high
CAR_X2_AGAIN = 1.55                   # the point at 3 s measured again
CAR_SIGMA = 0.05

# Simulated times of a fall from a table 0.76 m high (05-msr-stopwatch-lab), in s: 20 by hand and 20 with the
# acoustic stopwatch of phyphox. Made with numpy, seed 14, from a true time of 0.3936 s with a spread (standard
# deviation) of 0.05 s by hand and 0.0025 s for the acoustic stopwatch, rounded to the resolution of each watch.
HAND = [0.48, 0.40, 0.38, 0.41, 0.41, 0.40, 0.42, 0.31, 0.42, 0.36,
        0.43, 0.39, 0.34, 0.39, 0.34, 0.44, 0.39, 0.44, 0.34, 0.47]
ACOUSTIC = [0.395, 0.391, 0.390, 0.386, 0.393, 0.397, 0.394, 0.395, 0.396, 0.391,
            0.400, 0.391, 0.395, 0.400, 0.393, 0.394, 0.392, 0.394, 0.388, 0.392]
assert abs(sum(HAND) / 20 - 0.398) < 1e-9 and abs(max(HAND) - min(HAND) - 0.17) < 1e-9
assert abs(sum(ACOUSTIC) / 20 - 0.39335) < 1e-9 and abs(max(ACOUSTIC) - min(ACOUSTIC) - 0.014) < 1e-9


def log_axis(c, lo: int, hi: int, y: float = 0.0, unit: float = 1.0, labels: bool = True):
    """A log axis from 10^lo to 10^hi at height y, one decade for each `unit` of the drawing: a tick and its power of
    ten at each decade, and short ticks at 2 to 9 times each power. Gives back the map from a value to its x."""
    def X(v):
        return math.log10(v) * unit

    c.path([(X(10.0 ** lo) - 0.3 * unit, y), (X(10.0 ** hi) + 0.3 * unit, y)], color="ink", width=style.AXIS,
           arrow="->")
    for n in range(lo, hi + 1):
        c.tick((n * unit, y), (0, 1), length=4.0)
        if labels:
            c.label((n * unit, y), f"10^{{{n}}}", pos="below", size="footnotesize", gap=3, tick=True)
        if n < hi:
            for k in range(2, 10):
                c.tick((X(k * 10.0 ** n), y), (0, 1), length=2.0)
    return X


def stack_dots(c, values, x_of, y0: float, step: float, r: float = 2.0, color: str = "accent"):
    """A dot plot: one dot for each value at x_of(value), and dots of the same value stacked up from y0."""
    seen: dict[float, int] = {}
    for v in values:
        k = seen.get(round(v, 6), 0)
        seen[round(v, 6)] = k + 1
        c.point((x_of(v), y0 + (k + 0.5) * step), color=color, r=r)


def counts(values, lo: float, width: float, n: int) -> list[int]:
    """The number of values in each of n bins of the given width from lo. A value on the edge goes to the upper bin."""
    out = [0] * n
    for v in values:
        k = math.floor((v - lo) / width + 1e-9)
        if 0 <= k < n:
            out[k] += 1
    assert sum(out) == len(values), "a value is outside the bins"
    return out
