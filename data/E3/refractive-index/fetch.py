"""Fetch the refractive index of water, N-BK7 glass and fused silica, and check the copy in extract/.

Source: the refractiveindex.info database of M. N. Polyanskiy, Scientific Data 11, 94 (2024),
DOI 10.1038/s41597-023-02898-2, in the public domain under CC0 1.0. Release v2026-05-24, commit
aa6abb827d852dac62e30a3add14a4bf1b49c176 of https://github.com/polyanskiy/refractiveindex.info-database,
fetched on 2026-12-23. Three files of it:
  database/data/main/H2O/nk/Daimon-20.0C.yml      water at 20.0 C, M. Daimon and A. Masumura, Appl. Opt. 46, 3811 (2007);
  database/data/specs/schott/optical/N-BK7.yml    N-BK7, SCHOTT Zemax catalogue 2017-01-20b and the SCHOTT data sheet;
  database/data/main/SiO2/nk/Malitson.yml         fused silica at 20 C, I. H. Malitson, J. Opt. Soc. Am. 55, 1205 (1965).

Each file gives n by a Sellmeier formula with the wavelength in micrometres: formula 1 of the database,
n^2 - 1 = C1 + sum C(2i) lam^2 / (lam^2 - C(2i+1)^2), for silica, and formula 2,
n^2 - 1 = C1 + sum C(2i) lam^2 / (lam^2 - C(2i+1)), for water and N-BK7. The formulas hold from 0.182 to 1.129 um
(water), 0.3 to 2.5 um (N-BK7) and 0.21 to 6.7 um (silica).

Air or vacuum: the files of this release do not say. The release v2024-08-14 of the same database marks the water
file with wavelength_is_vacuum: true and n_is_absolute: true, and marks the N-BK7 and silica files with
wavelength_is_vacuum: false and n_is_absolute: false. So the water formula takes the wavelength in vacuum and gives n
relative to vacuum; the glass formulas take the wavelength in air and give n relative to air, as the SCHOTT data
sheet and Malitson do. indices.csv puts the same wavelength into each formula, as the database does. At 589 nm the
air and vacuum wavelengths differ by 0.16 nm, which moves n of water by about 5e-6.

The extract is the three files, under CC0 (LICENSE.md), and indices.csv, which this script writes. The files are
byte for byte as downloaded, with one change: the repository allows no en dash or em dash, so each en dash becomes
" to " (one in silica-malitson.yml, "0.21 to 3.71"). The SHA-256 check is on the download. indices.csv has the
columns wavelength_nm,water_20C,n_bk7,fused_silica, n to five decimals, an empty field where the wavelength lies
outside the range of a formula. The script downloads the files, checks their SHA-256, evaluates the formulas,
checks known values (the SCHOTT table of N-BK7, n_d of silica from Malitson, n_D of water) and checks that every
file in extract/ is the same as the one it makes.

The extract also has glasses.csv, a table of 26 optical glasses of the SCHOTT catalogue, taken from the files
database/data/specs/schott/optical/<glass>.yml of the same commit (SCHOTT Zemax catalogue 2017-01-20b). Those
files are not copied: the table keeps, for each glass, n_d and V_d as the file gives them, the six Sellmeier
coefficients B1 C1 B2 C2 B3 C3 (formula 2, wavelength in air, in um) and the range of the formula. The script
checks the SHA-256 of each download, and checks that the formula gives the n_d and V_d of the file, to 6e-4 in n_d
(some files round n_d to three decimals) and 0.2 in V_d. Chapter 13 draws the Abbe diagram from it.

Run: python fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/refractive-index.
python fetch.py --write writes extract/ again instead of checking it.

The extract also has water-absorption.csv, from database/data/main/H2O/nk/Segelstein.yml of the same commit:
D. J. Segelstein, The complex refractive index of water, master's thesis, University of Missouri-Kansas City
(1981), which the database gives for liquid water at 25 C and which continues the table of Hale and Querry (1973).
The file is a table of n and kappa against the wavelength in um. The script keeps the rows from 0.30 to 1.20 um,
with the columns wavelength_nm,n,kappa,alpha_per_m, where alpha = 4 pi kappa / lambda is the absorption
coefficient of the irradiance. The file itself is not copied. Chapter 13 draws alpha against the measurements of
Pope and Fry (1997).
"""
import hashlib
import os
import sys
import urllib.request

COMMIT = "aa6abb827d852dac62e30a3add14a4bf1b49c176"
BASE = "https://raw.githubusercontent.com/polyanskiy/refractiveindex.info-database/" + COMMIT + "/database/data/"
FILES = {  # name in extract/: (path in the database, SHA-256)
    "water-daimon-20C.yml": ("main/H2O/nk/Daimon-20.0C.yml",
                             "5c7ecfd88a13939f7801e3d4f2f8dc33c400f87952681ce59cd02b279ce82cb5"),
    "n-bk7-schott.yml": ("specs/schott/optical/N-BK7.yml",
                         "87da400af68251beaeb605a85fb949483fa082c609a5b1d78b4823cb9f4f65b8"),
    "silica-malitson.yml": ("main/SiO2/nk/Malitson.yml",
                            "c587670f397241ecb93a1af3279d6fe7ed67888e587e399074b0eab729c92b52"),
}
SEGELSTEIN = ("main/H2O/nk/Segelstein.yml", "27005e9b485366a02dde84e467a972595e0a4a98db36951ddcfeaf38dd9011b2")
COLUMNS = ["water_20C", "n_bk7", "fused_silica"]
WAVELENGTHS = ["404.7", "435.8", "486.1", "532", "546.1", "587.6", "589.3", "632.8", "650", "656.3", "700",
               "1064", "1310", "1550"]
GLASSES = {  # SCHOTT glass: SHA-256 of database/data/specs/schott/optical/<glass>.yml
    "N-BAF10": "276fdcdb039e68a5d1c81a7386e69f0165022453040e3bfecc143342ec62a9d4",
    "N-BAK4": "adf40f1b4ac4eefeea588a9f9cdb6c7bae3e1b286e369bb0f6d74fe202070d9f",
    "N-BALF4": "ac96f39980b457efccb6cab68deead5c9153578e3b787b34df24c43fde875a30",
    "N-BASF64": "541269e938e7f6bc188718f636491ae7d190044f647ecb9588d9fa5ed44a5a9c",
    "N-BK7": "87da400af68251beaeb605a85fb949483fa082c609a5b1d78b4823cb9f4f65b8",
    "N-F2": "85c50ba2f37383a07a3e7dd85cea8c25ef9c7e090500e73ac8398315fe6ddd0a",
    "N-FK5": "bc17efa7c6df47355adaa96cbb44b9d64830d74b70895efababcdaad239e697e",
    "N-FK51A": "28c827abfac451eda58b1653a68eebe6dd4761dbc1df54e2ae08360e047c9059",
    "N-K5": "a1c1542e633447a3cd273321cd3cca673c4d8bec7c06e7848951032584eb0656",
    "N-KF9": "215d2bd2fbee03911e7071c40bcced20284bab8ffb5d342eeb2a714a8311942c",
    "N-KZFS4": "76b33a99938afb24fdca12289c91a9fc6b01b24f0878207d78458b5f7bb57d13",
    "N-LAF21": "b125314d037380fac97259f5d418b663a368658e486b1b3aa00aa0120508731c",
    "N-LAK33B": "cd1b1ec7af8bd834f0edaf23cd551da4bb6c6159efdcac968611acc8bff89afa",
    "N-LAK9": "acf61521bdb993b84813d193e93b1927615ead7e737d009a499256591204e615",
    "N-LASF9": "62f81be46c57d0e48eaa55d8bce3158231dd757e422c8f7800e9c251c21ce497",
    "N-PK52A": "01b694b2f5f23fb7cd5a5b06fc9c751409be631302af34e37d166bcc8271c793",
    "N-SF10": "903b0d75860715c557b451d9ec47221fe0c336e8cf42b6dc8ca991b5fb531a5e",
    "N-SF11": "367d46bc83845957fcd9e0585ad3f34e960b33d935c7b799d888e831cd52abbc",
    "N-SF2": "04e2539c1a90c11d2eb5e55915f532cdcb508e119ef75de042f9755ffb7caad9",
    "N-SF5": "92bc99e37f6b53bdd22d4de226b91e5e1712f5517b44a8a2a43d910c807b4cc2",
    "N-SF57": "8fb01b990b55f347997b8c8f89fe8681f0e1d25e35a63774c0cf8824472cb9df",
    "N-SF6": "ac1d8ab1f1621dd6e8fde81744157b9efe5496d9587decc6a39d9bef018b47f1",
    "N-SF66": "5d67aa5cb966bd12b658dede7ed744067c3b3e6124a96525f086aebcdb37ae4b",
    "N-SK16": "82055b448e31f6a53deed2e4f6281d5230cb6d8d93fb40755b5b523b5197348b",
    "N-SSK8": "708d9eaae8b600f830a643a420b3540e84fa13c5b72ed00be809ddae8b974957",
    "N-ZK7": "60d2ff26905eb7fa2731db8bc53424586561498e1bccfa071776e4344dda3903",
}
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "refractive-index")
OUT = os.path.join(HERE, "extract")


def get(url: str, name: str) -> bytes:
    path = os.path.join(RAW, name)
    if not os.path.exists(path):
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        return f.read()


def clean(data: bytes) -> bytes:
    """The file for extract/: each en dash becomes " to ", and no en dash or em dash is left."""
    out = data.replace("\u2013".encode("utf-8"), b" to ")
    assert "\u2013".encode("utf-8") not in out and "\u2014".encode("utf-8") not in out
    return out


def formula(data: bytes):
    """The first formula entry of DATA: (type, (lo, hi) in um, coefficients)."""
    lines = data.decode("utf-8").splitlines()
    start = lines.index("DATA:")
    kind = rng = coef = None
    for ln in lines[start + 1:]:
        s = ln.strip()
        if kind is None and s.startswith("- type: formula "):
            kind = int(s.split()[-1])
        elif kind is not None and s.startswith("wavelength_range:") and rng is None:
            rng = tuple(float(x) for x in s.split(":")[1].split())
        elif kind is not None and s.startswith("coefficients:") and coef is None:
            coef = [float(x) for x in s.split(":")[1].split()]
            break
    assert kind in (1, 2) and len(rng) == 2 and len(coef) % 2 == 1
    return kind, rng, coef


def index(f, lam_nm: float):
    """n at lam_nm, or None outside the range of the formula."""
    kind, (lo, hi), c = f
    lam = lam_nm / 1000
    if not lo <= lam <= hi:
        return None
    s = 1 + c[0]
    for b, k in zip(c[1::2], c[2::2]):
        s += b * lam**2 / (lam**2 - (k * k if kind == 1 else k))
    return s**0.5


def table(fs) -> bytes:
    rows = ["wavelength_nm," + ",".join(COLUMNS)]
    for w in WAVELENGTHS:
        ns = [index(f, float(w)) for f in fs]
        rows.append(w + "," + ",".join("" if n is None else f"{n:.5f}" for n in ns))
    return ("\n".join(rows) + "\n").encode("ascii")


def spec(data: bytes, key: str) -> float:
    """The value of nd or Vd in the SPECS of a glass file."""
    for ln in data.decode("utf-8").splitlines():
        s = ln.strip()
        if s.startswith(key + ":"):
            return float(s.split(":")[1])
    raise KeyError(key)


def glass_table() -> bytes:
    rows = ["glass,nd,Vd,B1,C1,B2,C2,B3,C3,lo_um,hi_um"]
    for g, sha in GLASSES.items():
        data = get(BASE + "specs/schott/optical/" + g + ".yml", "schott-" + g + ".yml")
        assert hashlib.sha256(data).hexdigest() == sha, g + " has another SHA-256"
        kind, (lo, hi), c = f = formula(data)
        assert kind == 2 and len(c) == 7 and c[0] == 0, g
        nd, vd = spec(data, "nd"), spec(data, "Vd")
        n_d, n_f, n_c = (index(f, lam) for lam in (587.5618, 486.1327, 656.2725))
        assert abs(n_d - nd) < 6e-4 and abs((n_d - 1) / (n_f - n_c) - vd) < 0.2, g
        rows.append(",".join([g, f"{nd:g}", f"{vd:g}"] + [f"{x:.10g}" for x in c[1:]] + [f"{lo:g}", f"{hi:g}"]))
    return ("\n".join(rows) + "\n").encode("ascii")


def absorption_table(data: bytes) -> bytes:
    """Rows of the Segelstein table from 0.30 to 1.20 um: wavelength_nm,n,kappa,alpha_per_m."""
    text = data.decode("utf-8")
    assert "type: tabulated nk" in text and "temperature: 298" in text
    rows = ["wavelength_nm,n,kappa,alpha_per_m"]
    lam_prev = 0.0
    for ln in text.split("data: |", 1)[1].splitlines()[1:]:
        parts = ln.split()
        if len(parts) != 3:
            break
        lam, n, k = (float(x) for x in parts)
        assert lam > lam_prev
        lam_prev = lam
        if 0.30 <= lam <= 1.20:
            alpha = 4e6 * 3.141592653589793 * k / lam
            rows.append(f"{lam * 1000:.2f},{n:.6f},{k:.4e},{alpha:.4e}")
    assert len(rows) > 100
    return ("\n".join(rows) + "\n").encode("ascii")


def main():
    os.makedirs(RAW, exist_ok=True)
    data = {}
    for name, (path, sha) in FILES.items():
        data[name] = get(BASE + path, name)
        assert hashlib.sha256(data[name]).hexdigest() == sha, name + " has another SHA-256"
    water, bk7, silica = fs = [formula(data[n]) for n in FILES]
    assert water[0] == 2 and bk7[0] == 2 and silica[0] == 1
    assert b"temperature: 293.15" in data["water-daimon-20C.yml"]
    assert b"nd: 1.5168" in data["n-bk7-schott.yml"]
    # The SCHOTT data sheet of N-BK7 (as of 2014-02-01): n at 1529.6, 1060, 656.27 (C), 632.8, 589.29 (D),
    # 587.56 (d), 546.07 (e), 486.13 (F), 435.83 (g) and 404.66 nm (h), to five decimals.
    for lam, n in [(1529.6, 1.50091), (1060.0, 1.50669), (656.27, 1.51432), (632.8, 1.51509), (589.29, 1.51673),
                   (587.56, 1.51680), (546.07, 1.51872), (486.13, 1.52238), (435.83, 1.52668), (404.66, 1.53024)]:
        assert abs(index(bk7, lam) - n) < 1e-5, ("N-BK7", lam)
    assert abs(index(bk7, 587.6) - 1.5168) < 1e-4
    assert abs(index(silica, 587.6) - 1.4585) < 1e-4
    # Water: n_D = 1.3330 at 20 C relative to air (CRC Handbook). The formula gives n relative to vacuum,
    # larger by the index of air, 1.00027.
    assert abs(index(water, 589.3) - 1.333) < 1e-3
    assert abs(index(water, 589.3) / 1.00027 - 1.3330) < 1e-4
    assert index(water, 1310) is None and index(water, 1550) is None
    for f in fs:  # normal dispersion: n falls as the wavelength grows
        ns = [n for n in (index(f, float(w)) for w in WAVELENGTHS) if n is not None]
        assert all(a > b for a, b in zip(ns, ns[1:]))
    made = {name: clean(b) for name, b in data.items()}
    made["indices.csv"] = table(fs)
    made["glasses.csv"] = glass_table()
    seg = get(BASE + SEGELSTEIN[0], "segelstein.yml")
    assert hashlib.sha256(seg).hexdigest() == SEGELSTEIN[1], "Segelstein.yml has another SHA-256"
    made["water-absorption.csv"] = absorption_table(seg)
    if sys.argv[1:] == ["--write"]:
        os.makedirs(OUT, exist_ok=True)
        for name, b in made.items():
            with open(os.path.join(OUT, name), "wb") as f:
                f.write(b)
    assert sorted(os.listdir(OUT)) == sorted(made), "extract/ holds other files"
    for name, b in made.items():
        with open(os.path.join(OUT, name), "rb") as f:
            assert f.read() == b, "extract/" + name + " differs"
    print("ok: 3 files at commit", COMMIT[:12] + ",", len(WAVELENGTHS), "rows in indices.csv,", len(GLASSES), "glasses,",
          made["water-absorption.csv"].count(b"\n") - 1, "rows in water-absorption.csv")


if __name__ == "__main__":
    main()
