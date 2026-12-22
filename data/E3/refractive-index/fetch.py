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

Run: python fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/refractive-index.
python fetch.py --write writes extract/ again instead of checking it.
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
COLUMNS = ["water_20C", "n_bk7", "fused_silica"]
WAVELENGTHS = ["404.7", "435.8", "486.1", "532", "546.1", "587.6", "589.3", "632.8", "650", "656.3", "700",
               "1064", "1310", "1550"]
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
    if sys.argv[1:] == ["--write"]:
        os.makedirs(OUT, exist_ok=True)
        for name, b in made.items():
            with open(os.path.join(OUT, name), "wb") as f:
                f.write(b)
    assert sorted(os.listdir(OUT)) == sorted(made), "extract/ holds other files"
    for name, b in made.items():
        with open(os.path.join(OUT, name), "rb") as f:
            assert f.read() == b, "extract/" + name + " differs"
    print("ok: 3 files at commit", COMMIT[:12] + ",", len(WAVELENGTHS), "rows in indices.csv")


if __name__ == "__main__":
    main()
