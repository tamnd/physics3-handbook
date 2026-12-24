"""Write the extract of Rapior, Sengstock and Baev (2006): a Franck-Hertz curve of mercury, the spacings of its dips
against their order, and their Table I, and check it.

Source: G. Rapior, K. Sengstock and V. Baev, "New features of the Franck-Hertz experiment", American Journal of
Physics 74, 423-428 (2006), doi:10.1119/1.2174033. The authors' copy is at
https://www.physik.uni-jena.de/pafmedia/9356/paper-rapior-sengstock-baev.pdf (fetched on 2026-12-23). The values were
read on 2026-12-24 from the images of the figures in that file (300 pixels to the inch).

The tube is a commercial mercury tube without the first grid; the distance from the cathode to the grid G2 is
L = 7 mm (page 424). The curve of Fig. 3 was taken at 170 degrees Celsius. It plots the current to the anode in nA
against the accelerating voltage U2 from 0 to 60 V and has 12 dips. The authors mark the 4th and the 12th dip, 39.1 V
apart, so the mean spacing is 4.89 V; the spacing of the 4th and the 5th dip is 4.78 V and that of the 11th and the
12th 5.03 V. The thick line of the curve was followed column by column on the image after the thin dashed lines were
removed, and the values were converted with the ticks of the axes (0 to 60 V, 0 to 30 nA); one pixel is 0.067 V and
0.064 nA. The extract gives the current every 0.25 V from 0.25 V to 59.0 V, the median of the pixels within 0.04 V,
and it is good to about 0.1 V and 0.15 nA. Near the right edge of the frame the line could not be followed.

Fig. 7 plots the spacing Delta E(n) of the dips n - 1 and n against n for four temperatures, 145, 160, 175 and
190 degrees Celsius, with straight lines. The marks were found on the image by their shape, and their centres give the
spacings to about 0.005 V. Table I prints the slopes dDelta E/dn of the four lines and a mean free path lambda for
each. The paper's model is Delta E(n) = [1 + (2n - 1) lambda/L] E_a (its Eq. 3), so Delta E(0.5) = E_a (Eq. 4) and
lambda = (L/(2 E_a)) dDelta E/dn (Eq. 5). The printed lambda follow from Eq. 5 with E_a = 4.67 eV and L = 10 mm,
not with the L = 7 mm of the text; with 7 mm they would be 0.7 times as large. The paper fits lambda = k_B T/(p sigma)
(Eq. 6), with the vapour pressure p = 8.7 x 10^(9 - 3110/T) Pa for 300 K to 500 K (Eq. 7), to its values of lambda
and gets sigma = (2.1 +- 0.1) x 10^-19 m^2. From nine temperatures between 140 and 200 degrees Celsius it finds the
mean Delta E(0.5) = 4.65 +- 0.03 V, close to the 4.67 eV of the level 6 3P0.

Run: python3 -I fetch.py           writes the three files of extract/ and SHA256SUMS
     python3 -I fetch.py --check   checks the extract against SHA256SUMS and the tables, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILES = ("fig3-curve.csv", "fig7-spacings.csv", "table1.csv")

# Fig. 3: the anode current in nA at U2 = 0.25 V, 0.50 V, ..., 59.00 V
FIG3 = """
0.14 0.11 0.11 0.11 0.11 0.11 0.14 0.11 0.11 0.11 0.11 0.11 0.11 0.11 0.11 0.14 0.11 0.11 0.11 0.14 0.11 0.11 0.14
0.17 0.12 0.14 0.17 0.14 0.17 0.17 0.17 0.17 0.20 0.20 0.24 0.17 0.27 0.27 0.27 0.36 0.33 0.30 0.33 0.33 0.36 0.40
0.40 0.43 0.49 0.49 0.49 0.52 0.52 0.52 0.52 0.49 0.49 0.54 0.52 0.59 0.56 0.62 0.68 0.78 0.91 0.97 1.07 1.10 1.13
1.13 1.10 1.07 1.04 0.97 0.91 0.88 0.84 0.81 0.88 0.94 1.07 1.26 1.52 1.79 1.97 2.13 2.19 2.22 2.13 2.03 1.87 1.74
1.55 1.42 1.28 1.23 1.26 1.29 1.42 1.68 2.06 2.61 3.03 3.44 3.80 3.86 3.80 3.54 3.31 3.03 2.77 2.32 2.03 1.84 1.68
1.65 1.74 1.97 2.35 3.09 3.83 4.60 5.53 6.04 6.23 6.17 5.82 5.30 4.82 4.12 3.51 3.09 2.64 2.35 2.29 2.29 2.67 3.35
4.08 5.24 6.56 7.90 8.91 9.38 9.57 9.09 8.58 7.58 6.59 5.75 4.89 4.12 3.54 3.31 3.28 3.64 4.37 5.24 6.68 8.45 10.42
11.82 13.04 13.71 13.50 12.78 11.66 10.24 8.99 7.65 6.33 5.46 4.89 4.53 4.69 5.27 6.27 7.90 10.28 12.07 14.74 16.69
17.83 18.49 18.20 17.14 15.60 13.97 11.75 10.02 8.72 7.55 6.75 6.49 6.78 7.71 9.47 11.40 14.19 17.27 20.25 22.61
23.94 24.71 24.13 23.17 20.96 18.65 16.58 14.25 12.20 10.53 9.76 9.44 9.96 11.37 13.16 15.92 19.23 23.06 26.16
29.27 31.87 32.80 32.73 31.55 29.46 27.15 24.30 21.09 18.99 17.11 15.83 15.09 15.36 15.99
""".split()
# Fig. 7: temperature (degrees Celsius), then "n/spacing" with the spacing in volts
FIG7 = {
    145: "3/4.881 4/4.947 5/5.059",
    160: "5/4.896 6/4.953 7/5.003 8/5.039",
    175: "4/4.742 5/4.760 6/4.767 7/4.841 8/4.840 9/4.900 10/4.949 11/5.006",
    190: "5/4.743 6/4.691 7/4.726 8/4.743 9/4.760 10/4.794 11/4.850",
}
# Table I as printed: temperature (degrees Celsius), dDelta E/dn (V), lambda (mm)
TABLE1 = [(145, "0.091", "0.097"), (160, "0.049", "0.052"), (175, "0.039", "0.041"), (190, "0.02", "0.022")]


def spacings(t: int) -> list[tuple[int, float]]:
    return [(int(a), float(b)) for a, b in (p.split("/") for p in FIG7[t].split())]


def slope(pts: list[tuple[int, float]]) -> float:
    mx = sum(x for x, _ in pts) / len(pts)
    my = sum(y for _, y in pts) / len(pts)
    return sum((x - mx) * (y - my) for x, y in pts) / sum((x - mx) ** 2 for x, _ in pts)


def dips() -> list[float]:
    """The voltages of the local minima of Fig. 3 above 10 V, each the lowest point within 1 V."""
    cur = [float(v) for v in FIG3]
    out = []
    for k in range(4, len(cur) - 1):
        if 10 < 0.25 * (k + 1) and cur[k] == min(cur[k - 4:k + 5]) and cur[k] < cur[k - 1]:
            out.append(0.25 * (k + 1))
    return out


def text() -> dict[str, str]:
    a = ["# Rapior, Sengstock and Baev, Am. J. Phys. 74, 423 (2006), Fig. 3 (mercury tube at 170 degrees Celsius),"
         " read from the image by data/Q1/rapior2006/fetch.py; about 0.1 V and 0.15 nA",
         "voltage_V,current_nA"]
    a += [f"{0.25 * (k + 1):.2f},{v}" for k, v in enumerate(FIG3)]
    b = ["# Rapior, Sengstock and Baev (2006), Fig. 7: spacing of the dips n - 1 and n of the mercury tube, read from"
         " the image by data/Q1/rapior2006/fetch.py; about 0.005 V",
         "temperature_C,n,spacing_V"]
    b += [f"{t},{n},{s:.3f}" for t in FIG7 for n, s in spacings(t)]
    c = ["# Rapior, Sengstock and Baev (2006), Table I as printed; the mean free path follows from their Eq. 5 with"
         " E_a = 4.67 eV and L = 10 mm (the text gives L = 7 mm)",
         "temperature_C,slope_V,mean_free_path_mm"]
    c += [f"{t},{s},{m}" for t, s, m in TABLE1]
    return {"fig3-curve.csv": "\n".join(a) + "\n", "fig7-spacings.csv": "\n".join(b) + "\n",
            "table1.csv": "\n".join(c) + "\n"}


def sha(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()


def main() -> int:
    assert len(FIG3) == 236 and sum(len(FIG7[t].split()) for t in FIG7) == 22
    d = dips()
    # the dips 3 to 12 lie above 10 V; the 4th and the 12th are 39.1 V apart in the paper
    assert len(d) == 10, d
    assert abs(d[-1] - d[1] - 39.1) < 0.4, d
    for t, s, m in TABLE1:
        assert abs(slope(spacings(t)) - float(s)) < 0.006, (t, slope(spacings(t)), s)
        assert abs(float(s) * 10 / (2 * 4.67) - float(m)) < 0.0015, (t, s, m)
    t = text()
    if "--check" in sys.argv:
        sums = dict(reversed(ln.split()) for ln in open(os.path.join(HERE, "SHA256SUMS")) if ln.strip())
        bad = [f for f in FILES if sums.get("extract/" + f) != sha(t[f])
               or open(os.path.join(OUT, f)).read() != t[f]]
        print("bad:", bad if bad else "none")
        return 1 if bad else 0
    os.makedirs(OUT, exist_ok=True)
    for f in FILES:
        with open(os.path.join(OUT, f), "w") as fh:
            fh.write(t[f])
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as fh:
        for f in FILES:
            fh.write(f"{sha(t[f])}  extract/{f}\n")
    print("wrote", ", ".join(FILES))
    return 0


if __name__ == "__main__":
    sys.exit(main())
