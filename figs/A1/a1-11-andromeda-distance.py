"""A1, Chapter 11, fig:hub-distances. Four distances of the Andromeda Galaxy in kpc. Opik (1922, opik1922): 450 kpc
from its rotation and brightness. Hubble (1929, hubble1929m31, p. 123): 275 kpc from 40 Cepheids, with the zero point
of Shapley. This chapter: 817 kpc from Hubble's Var 1 and the law of fig:hub-pl-gaia (ex:hub-andromeda-distance).
McConnachie (2012, mcconnachie2012): 783 kpc, the mean of modern methods, with its error of 25 kpc.

The program checks the distance of ex:hub-andromeda-distance from LAW of _a1_11: P = 31.4 days and V = 19.4 give
M_V = -5.16 and 817 kpc.
"""

from phb.figlib import figure, style
from phb.figlib import physics as ph

from _a1_11 import distance, galaxy, law

M_V1 = round(law(31.4), 2)
OURS = distance(19.4, M_V1) / 1000
assert M_V1 == -5.16 and round(OURS) == 817
M31 = galaxy("Andromeda")
assert M31["d_kpc"] == 783 and M31["d_err_plus_kpc"] == 25
BARS = [("Öpik 1922", 450.0, None), ("Hubble 1929", 275.0, None), ("this chapter", round(OURS), None),
        ("McConnachie 2012", M31["d_kpc"], M31["d_err_plus_kpc"])]

ALT = ("A bar chart of four distances of the Andromeda Galaxy, in kiloparsecs on a scale from 0 to 900. From the "
       "top: Öpik 1922, 450; Hubble 1929, 275, the shortest; this chapter, 817; McConnachie 2012, 783, with a small "
       "error bar of 25. The last two bars are nearly equal, and almost three times as long as Hubble's.")


@figure("a1-11-andromeda-distance", size=(4.25, 1.9), aspect="auto", alt=ALT)
def distances(c):
    f = ph.Frame(c, (0.0, 900.0), (0.0, 4.0), box=(1.25, 0.0, 4.0, 1.5))
    f.axes("d", "", "kpc", "", xticks=[0, 200, 400, 600, 800], yticks=[], grid=False, over=(0.1, 0.0))
    for k, (name, d, err) in enumerate(BARS):
        y = 3.5 - k
        c.polygon([f(0, y - 0.3), f(d, y - 0.3), f(d, y + 0.3), f(0, y + 0.3)], color=None,
                  fill="series1" if k == 2 else "light")
        c.text(f(0, y), name, pos="left", gap=3, size="footnotesize")
        c.text(f(d, y), f"{d:.0f}", pos="right", gap=6 if err else 2, size="footnotesize")
        if err:
            c.path([f(d - err, y), f(d + err, y)], color="ink", width=style.CTRL)
