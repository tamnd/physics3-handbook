"""F1, Chapter 10, fig:ssm-blast-end. The radius of the front of a blast of 16.6 kt against the time, on log axes:
the law of the strong blast (_f1_10.law_radius), a front that goes on at the speed of sound from the point where the law
gives U = c_s (_f1_10.T_CS, R_CS), the radii of Taylor's table and the radius R0 = (E/p0)^(1/3) dotted.
"""

from phb.figlib import FULL, figure

from _f1_01 import Frame
from _f1_10 import C_SOUND, E_KT, R0_BLAST, R_CS, T_CS, TRINITY, law_radius

XR, YR = (1e-4, 3), (10, 2000)

ALT = ("A graph on log axes of the radius R of the front in metres, from 10 to 2000 up, against the time t in "
       "seconds, from 0.0001 to 3 across. A straight line in the accent, marked strong blast, rises from about 15 m "
       "at 0.0001 s to about 900 m at 3 s. A hollow dot on it at 0.53 s and 450 m starts a dashed curve, marked "
       "speed of sound, that bends up above the line to about 1300 m at 3 s. Dots of Taylor's table lie on the accent line "
       "between 0.0001 s and 0.06 s. A dotted level line near 890 m is marked R0.")


@figure("f1-10-blast-end", size=(FULL, 2.7), alt=ALT)
def blast_end(c):
    f = Frame(c, XR, YR, (0, 0, 4.3, 2.2), logx=True, logy=True)
    f.axes(xlabel=r"$t$ (s)", ylabel=r"$R$ (m)", xticks=[1e-4, 1e-3, 1e-2, 1e-1, 1],
           yticks=[10, 100, 1000], xticklabels=["0.0001", "0.001", "0.01", "0.1", "1"],
           yticklabels=["10", "100", "1000"])
    c.path([f(1e-4, law_radius(1e-4, E_KT)), f(3, law_radius(3, E_KT))], color="accent", width=1.0)
    ts = [T_CS * (3 / T_CS) ** (i / 60) for i in range(61)]
    c.path(f.pts(ts, [R_CS + C_SOUND * (t - T_CS) for t in ts]), color="ink", width=0.8, dash="dashed")
    f.mark(T_CS, R_CS, hollow=True, r=2.2)
    f.hline(R0_BLAST, color="muted", width=0.6, dash="dotted")
    for t, r in TRINITY:
        f.mark(t, r, r=1.6)
    c.text(f(3e-4, law_radius(3e-4, E_KT)), "strong blast", pos="above left", gap=6, color="accent")
    c.text(f(2.0, R_CS + C_SOUND * (2.0 - T_CS)), "speed of sound", pos="above left", gap=6, halo=True)
    c.text(f(1e-4, R0_BLAST), r"$R_0$", pos="below right", gap=3, color="mutedtext")
