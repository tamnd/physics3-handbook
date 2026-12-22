"""Write the extract of Tables I and II of Moseley (1914), the X-ray lines of 38 elements, and check it.

Source: H. G. J. Moseley, "The high-frequency spectra of the elements. Part II", Philosophical Magazine, series 6,
27, 703-713 (1914), doi:10.1080/14786440408635141. The values below were typed from Table I (page 708) and
Table II (page 710) of a scan of the volume at the Internet Archive (londonedinburg6271914lond) on 2026-12-22 and
read twice against the scan.

Table I gives the K series: the wavelength of the alpha line and of the beta line in units of 1e-8 cm, Moseley's
Q_K = sqrt(nu / (3/4 nu_0)) of the alpha line, nu_0 the Rydberg frequency, and the atomic number N. It includes the
values of Part I (1913) for calcium to zinc. Table II gives the L series: the alpha, beta, phi and gamma lines,
Q_L = sqrt(nu / (5/36 nu_0)) of the alpha line, and N. Moseley computed the wavelengths from n lambda = 2 d sin(theta)
with d = 8.454e-8 cm for the crystal of potassium ferrocyanide (page 707). An empty cell is a line that Moseley did
not measure. Two printed values are kept as printed and noted: the beta line of manganese, 1.818, which is shorter
than the beta line of iron and cannot be right (the beta line of manganese is near 1.91); and the alpha line of
praseodymium, (2.471), printed in brackets because it coincides with the beta line of lanthanum (page 710).

Run: python3 -I fetch.py           writes extract/k-series.csv, extract/l-series.csv and SHA256SUMS
     python3 -I fetch.py --check   checks the extract against SHA256SUMS and the tables, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILES = ("k-series.csv", "l-series.csv")

# Table I: element, symbol, alpha (1e-8 cm), Q_K, N, beta (1e-8 cm or "")
TABLE1 = [
    ("Aluminium", "Al", "8.364", "12.05", 13, "7.912"), ("Silicon", "Si", "7.142", "13.04", 14, "6.729"),
    ("Chlorine", "Cl", "4.750", "16.00", 17, ""), ("Potassium", "K", "3.759", "17.98", 19, "3.463"),
    ("Calcium", "Ca", "3.368", "19.00", 20, "3.094"), ("Titanium", "Ti", "2.758", "20.99", 22, "2.524"),
    ("Vanadium", "V", "2.519", "21.96", 23, "2.297"), ("Chromium", "Cr", "2.301", "22.98", 24, "2.093"),
    ("Manganese", "Mn", "2.111", "23.99", 25, "1.818"), ("Iron", "Fe", "1.946", "24.99", 26, "1.765"),
    ("Cobalt", "Co", "1.798", "26.00", 27, "1.629"), ("Nickel", "Ni", "1.662", "27.04", 28, "1.506"),
    ("Copper", "Cu", "1.549", "28.01", 29, "1.402"), ("Zinc", "Zn", "1.445", "29.01", 30, "1.306"),
    ("Yttrium", "Y", "0.838", "38.1", 39, ""), ("Zirconium", "Zr", "0.794", "39.1", 40, ""),
    ("Niobium", "Nb", "0.750", "40.2", 41, ""), ("Molybdenum", "Mo", "0.721", "41.2", 42, ""),
    ("Ruthenium", "Ru", "0.638", "43.6", 44, ""), ("Palladium", "Pd", "0.584", "45.6", 46, ""),
    ("Silver", "Ag", "0.560", "46.6", 47, ""),
]
# Table II: element, symbol, alpha, Q_L, N, beta, phi, gamma (1e-8 cm or "")
TABLE2 = [
    ("Zirconium", "Zr", "6.091", "32.8", 40, "", "", ""), ("Niobium", "Nb", "5.749", "33.8", 41, "5.507", "", ""),
    ("Molybdenum", "Mo", "5.423", "34.8", 42, "5.187", "", ""),
    ("Ruthenium", "Ru", "4.861", "36.7", 44, "4.660", "", ""), ("Rhodium", "Rh", "4.622", "37.7", 45, "", "", ""),
    ("Palladium", "Pd", "4.385", "38.7", 46, "4.168", "", "3.928"),
    ("Silver", "Ag", "4.170", "39.6", 47, "", "", ""), ("Tin", "Sn", "3.619", "42.6", 50, "", "", ""),
    ("Antimony", "Sb", "3.458", "43.6", 51, "3.245", "", ""),
    ("Lanthanum", "La", "2.676", "49.5", 57, "2.471", "2.424", "2.313"),
    ("Cerium", "Ce", "2.567", "50.6", 58, "2.360", "2.315", "2.209"),
    ("Praseodymium", "Pr", "(2.471)", "51.5", 59, "2.265", "", ""),
    ("Neodymium", "Nd", "2.382", "52.5", 60, "2.175", "", ""),
    ("Samarium", "Sm", "2.208", "54.5", 62, "2.008", "1.972", "1.893"),
    ("Europium", "Eu", "2.130", "55.5", 63, "1.925", "1.888", "1.814"),
    ("Gadolinium", "Gd", "2.057", "56.5", 64, "1.853", "1.818", ""),
    ("Holmium", "Ho", "1.914", "58.6", 66, "1.711", "", ""),
    ("Erbium", "Er", "1.790", "60.6", 68, "1.591", "1.563", ""),
    ("Tantalum", "Ta", "1.525", "65.6", 73, "1.330", "", "1.287"),
    ("Tungsten", "W", "1.486", "66.5", 74, "", "", ""),
    ("Osmium", "Os", "1.397", "68.5", 76, "1.201", "", "1.172"),
    ("Iridium", "Ir", "1.354", "69.6", 77, "1.155", "", "1.138"),
    ("Platinum", "Pt", "1.316", "70.6", 78, "1.121", "", "1.104"),
    ("Gold", "Au", "1.287", "71.4", 79, "1.092", "", "1.078"),
]
NOTES = {("K", "Mn"): "beta as printed; it cannot be right, the beta line of manganese is near 1.91",
         ("L", "Pr"): "alpha printed in brackets: it coincides with the beta line of lanthanum"}


def table(series: str, rows) -> str:
    if series == "K":
        out = ["element,symbol,N,alpha_1e-8cm,beta_1e-8cm,Q_K,note"]
        out += [f"{e},{s},{n},{a},{b},{q},{NOTES.get(('K', s), '')}" for e, s, a, q, n, b in rows]
    else:
        out = ["element,symbol,N,alpha_1e-8cm,beta_1e-8cm,phi_1e-8cm,gamma_1e-8cm,Q_L,note"]
        out += [f"{e},{s},{n},{a.strip('()')},{b},{p},{g},{q},{NOTES.get(('L', s), '')}"
                for e, s, a, q, n, b, p, g in rows]
    return "\n".join(out) + "\n"


def texts() -> dict[str, str]:
    return {"k-series.csv": table("K", TABLE1), "l-series.csv": table("L", TABLE2)}


def sha(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()


def main() -> int:
    assert len(TABLE1) == 21 and len(TABLE2) == 24
    nu0 = 3.28984e15   # the Rydberg frequency, Hz; Moseley's Q agree with his wavelengths to about 0.5 percent
    for k, rows in ((3 / 4, TABLE1), (5 / 36, TABLE2)):
        for _, s, a, q, *_ in rows:
            Q = (2.99792458e10 / (float(a.strip("()")) * 1e-8) / (k * nu0)) ** 0.5
            assert abs(Q / float(q) - 1) < 0.006, (s, Q, q)
    t = texts()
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
