"""F1, Chapter 8, fig:bio-heartbeats. The number of heartbeats in the longest recorded life, the heart rate of Brody's
law times the longest life of AnAge, for the 884 mammals other than bats and whales, on log-log axes. The line in the
accent is the fit by least squares to the logarithms; the dashed line is the median. The house mouse, the person and
the African elephant are marked.
"""

from phb.figlib import WIDE, figure

from _f1_01 import Frame, log_ticks
from _f1_08 import BATS_WHALES, BEATS, BT_REST, ELEPHANT, HUMAN, MOUSE, beats, lg

XR, YR = (1e-3, 1e4), (1e8, 3e10)
REST = sorted(b for _, _, o, _, b in BEATS if o not in BATS_WHALES)
MEDIAN = REST[len(REST) // 2]
GAP = {"mouse": 21, "person": 5, "elephant": 15}                    # the labels clear the fit line and the dots


def fitb(m):
    return 10 ** (BT_REST[2] + BT_REST[0] * lg(m))


ALT = ("A graph on log axes of the number of heartbeats in a life, from one hundred million to 30 billion up, "
       "against the mass m in kilograms, from 0.001 to 10 000 across. About nine hundred grey dots form a flat band, "
       "mostly between about 500 million and 3 billion. A straight line in the accent falls slowly across the band, "
       "and a dashed grey line marks its middle, a little above one billion. Dots marked mouse and elephant lie "
       "near the band; a dot marked person lies above it, near 5 billion.")


@figure("f1-08-heartbeats", size=(WIDE, 2.6), alt=ALT)
def heartbeats(c):
    f = Frame(c, XR, YR, (0, 0, 3.3, 2.1), logx=True, logy=True)
    xt, xl = log_ticks(-3, 4)
    f.axes(xlabel=r"$m$ (kg)", ylabel=r"beats in a life", xticks=xt[::1], yticks=[1e8, 1e9, 1e10],
           xticklabels=xl, yticklabels=["10^{8}", "10^{9}", "10^{10}"])
    for _, _, o, m, b in BEATS:
        if o not in BATS_WHALES:
            f.mark(m, b, color="muted", r=0.9)
    f.hline(MEDIAN, color="muted", width=0.8, dash="dashed")
    c.path([f(1.3e-3, fitb(1.3e-3)), f(8e3, fitb(8e3))], color="accent", width=1.0)
    for row, name in ((MOUSE, "mouse"), (HUMAN, "person"), (ELEPHANT, "elephant")):
        b = beats(row[3], row[4])
        f.mark(row[3], b, color="ink", r=2.2)
        pos = "below" if name == "mouse" else "above"
        c.text(f(row[3], b), name, pos=pos, gap=GAP[name], halo=(name != "person"))
