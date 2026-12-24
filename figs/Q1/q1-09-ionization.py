"""Q1, Chapter 9, fig:frh-ionization. The first ionization energy of the neutral atoms from hydrogen (Z = 1) to hassium
(Z = 108), from the NIST Atomic Spectra Database (data/Q1/nist-ionization). Dots are measured values; open circles
are the values that the database marks as calculated or semi-empirical (H, Pr, Pa, Fm, Md and Z = 104 to 108). The
noble gases sit at the peaks and the alkali metals in the troughs; both are labelled, and so is mercury. The program
checks the values that the text quotes: He 24.59, Ne 21.56, Ar 15.76, Na 5.139, Hg 10.44 and Cs 3.894 eV.
"""

from _q1_01 import rows

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A graph of the first ionization energy from 0 to 26 eV against the atomic number Z from 0 to 110. A line "
       "joins dots for each element. The line has sharp peaks at He near 24.6 eV, Ne near 21.6 eV, Ar near 15.8 eV, "
       "Kr near 14.0 eV, Xe near 12.1 eV and Rn near 10.7 eV, each labelled, and after each peak it drops to a "
       "labelled trough at Li, Na, K, Rb, Cs and Fr, between 3.9 and 5.4 eV. A smaller peak at Z equal to 80 near "
       "10.4 eV is labelled Hg. Between the troughs the line climbs "
       "unevenly. A few open circles mark values that are not measured, most of them at Z equal to 100 and above.")

IE = [(int(r["Z"]), r["symbol"], float(r["ie_eV"]), r["kind"]) for r in rows("nist-ionization", "ionization")]
BY = {s: e for z, s, e, k in IE}
assert len(IE) == 108 and [z for z, *_ in IE] == list(range(1, 109))
assert [f"{BY[s]:.2f}" for s in ("He", "Ne", "Ar", "Hg")] == ["24.59", "21.56", "15.76", "10.44"]
assert f"{BY['Na']:.3f}" == "5.139" and f"{BY['Cs']:.3f}" == "3.894"
NOBLE = ("He", "Ne", "Ar", "Kr", "Xe", "Rn")
ALKALI = ("Li", "Na", "K", "Rb", "Cs", "Fr")
Z = {s: z for z, s, e, k in IE}


@figure("q1-09-ionization", size=(FULL, 2.9), alt=ALT)
def ionization(c):
    g = ph.Frame(c, (0, 110), (0, 26), box=(0, 0, 8.6, 3.6))
    g.axes("Z", "E_\\mathrm{i}", "", "eV", xticks=range(0, 111, 10), yticks=range(0, 27, 5), grid=False)
    c.path([g(z, e) for z, s, e, k in IE], color="muted", width=style.CTRL)
    for z, s, e, k in IE:
        c.point(g(z, e), color="series1", r=1.5, hollow=k != "measured")
    for s in NOBLE:
        c.text(g(Z[s], BY[s]), s, pos="above", size="footnotesize", color="series1", gap=3)
    for s in ALKALI:
        c.text(g(Z[s], BY[s]), s, pos="below", size="footnotesize", color="series2", gap=3)
    c.text(g(Z["Hg"], BY["Hg"]), "Hg", pos="above", size="footnotesize", gap=3)
