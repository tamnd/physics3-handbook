"""F1, Chapter 9, fig:pwl-b-cutoff. The b-value by the maximum likelihood, eq:pwl-b-mle, from the earthquakes of
magnitude M_c or more of the five years of data/F1/usgs-comcat, against M_c from 4.0 to 7.0 in tenths
(_f1_09.B_CUT). The bars are plus and minus the standard uncertainty b/sqrt(n). The dot at 5.5, the start of the fit
of sec:pwl-gutenberg-richter, is in the accent.
"""

from phb.figlib import WIDE, figure

from _f1_01 import Frame
from _f1_09 import B_CUT

XR, YR = (3.85, 7.15), (0.6, 1.6)

ALT = ("A graph of the b-value, from 0.6 to 1.6 up, against the lowest magnitude M c of the fit, from 4 to 7 across, "
       "with a dot for each tenth. From 0.76 at 4.0 the dots rise steeply to about 1.23 at 4.5, stay between 1.15 "
       "and 1.23 up to 4.9, and fall to about 1.07 at 5.2. From 5.2 to 6.7 they lie between about 0.98 and 1.08. The "
       "dot at 5.5 is in the accent, at 1.06. Above 6.7 the dots rise to about 1.2. The vertical bars through the "
       "dots are short at the left and grow to the right, to about plus and minus 0.15 at 7.0.")


@figure("f1-09-b-cutoff", size=(WIDE, 2.8), alt=ALT)
def b_cutoff(c):
    f = Frame(c, XR, YR, (0, 0, 3.6, 2.4))
    f.axes(xlabel=r"$M_\text{c}$", ylabel=r"$b$", xticks=[4, 5, 6, 7], yticks=[0.6, 0.8, 1.0, 1.2, 1.4, 1.6],
           xticklabels=["4", "5", "6", "7"], yticklabels=["0.6", "0.8", "1.0", "1.2", "1.4", "1.6"])
    for mc, (_, _, b, u) in sorted(B_CUT.items()):
        col = "accent" if round(mc * 10) == 55 else "ink"
        c.path([f(mc, b - u), f(mc, b + u)], color=col, width=0.6)
        f.mark(mc, b, color=col, r=1.6)
    b55 = B_CUT[5.5][2]
    c.text(f(5.5, b55), f"${b55:.2f}$", pos="below", gap=9, color="accent")
