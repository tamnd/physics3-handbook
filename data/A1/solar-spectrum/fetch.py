"""Fetch the Kitt Peak solar flux atlas of R. L. Kurucz (2005) and write the visible part of it.

Source: R. L. Kurucz, "New atlases for solar flux, irradiance, central intensity, and limb intensity",
Memorie della Societa Astronomica Italiana Supplementi 8, 189 (2005); the file
http://kurucz.harvard.edu/sun/fluxatlas2005/solarfluxintwl.asc, fetched on 2026-12-22. The atlas is a new
reduction of the Fourier transform spectra of the Sun seen as a star that J. Brault and L. Testerman took with the
McMath telescope at Kitt Peak in 1980 and 1981, the scans of the Solar Flux Atlas of Kurucz, Furenlid, Brault and
Testerman (1984). It gives the residual flux (the flux divided by the continuum, so 1 between the lines) from 300 nm
to 1000 nm in steps of 0.0005 nm, with air wavelengths in the frame of the Sun (the gravitational redshift
removed), and with a model of the lines of the Earth's air divided out. The resolving power of the scans is
340 000 to 520 000.

The extract `atlas.csv` keeps 380 nm to 700 nm in steps of 0.01 nm: each row is the mean of the residual flux over
a box 0.01 nm wide centred on its wavelength (21 points, the two end points with half weight), as a spectrograph of
resolution 0.01 nm would see it. The extract `windows.csv` keeps two short windows at the full step of 0.0005 nm:
the sodium D lines and the H-alpha line of hydrogen.

Run: python3 -I fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/solar-spectrum.
"""
import hashlib
import os
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "solar-spectrum")
URL = "http://kurucz.harvard.edu/sun/fluxatlas2005/solarfluxintwl.asc"
RAW_SHA256 = "372cc480d9387ad214937992b31b39fd3dd0f8c0232e7de8178a45c9af1073da"
START, STEP = 300.0, 0.0005  # first wavelength and step of the atlas (nm)
LO, HI, BIN = 380.0, 700.0, 20  # range of atlas.csv (nm) and its step in points of the atlas (0.01 nm)
# name, first and last wavelength (nm) of each window at the full step
WINDOWS = [("Na D", 588.70, 589.90), ("H-alpha", 656.00, 657.20)]


def load() -> list[float]:
    path = os.path.join(RAW, "solarfluxintwl.asc")
    if not os.path.exists(path):
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=600) as r, open(path + ".part", "wb") as f:
            f.write(r.read())
        os.replace(path + ".part", path)
    digest = hashlib.sha256(open(path, "rb").read()).hexdigest()
    if digest != RAW_SHA256:
        print(f"the raw file changed: SHA-256 {digest}, before {RAW_SHA256}; check the atlas")
    flux = []
    with open(path) as f:
        for ln in f:
            p = ln.split()
            if len(p) != 2:
                continue
            try:
                wl, fx = float(p[0]), float(p[1])
            except ValueError:
                continue
            assert abs(wl - (START + STEP * len(flux))) < 1e-6, (wl, len(flux))
            flux.append(fx)
    assert len(flux) == 1400001, len(flux)
    return flux


def index(wl: float) -> int:
    return round((wl - START) / STEP)


def main():
    os.makedirs(RAW, exist_ok=True)
    flux = load()
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    path = os.path.join(HERE, "extract", "atlas.csv")
    half = BIN // 2
    with open(path, "w") as f:
        f.write("# The residual flux of the Sun seen as a star from 380 to 700 nm, the mean over a box 0.01 nm wide,"
                " from the Kitt Peak flux atlas of Kurucz (2005), by data/A1/solar-spectrum/fetch.py; air"
                " wavelengths in nm in the frame of the Sun; the flux is 1 at the continuum\n")
        f.write("wl_air_nm,residual_flux\n")
        n = 0
        for i in range(index(LO), index(HI) + 1, BIN):
            box = flux[i - half + 1:i + half]
            mean = (sum(box) + 0.5 * (flux[i - half] + flux[i + half])) / BIN
            f.write(f"{START + STEP * i:.2f},{mean:.4f}\n")
            n += 1
    check(path, "extract/atlas.csv")
    path = os.path.join(HERE, "extract", "windows.csv")
    with open(path, "w") as f:
        f.write("# Two windows of the Kitt Peak flux atlas of Kurucz (2005) at its full step of 0.0005 nm, by"
                " data/A1/solar-spectrum/fetch.py; air wavelengths in nm in the frame of the Sun; the flux is 1 at"
                " the continuum\n")
        f.write("window,wl_air_nm,residual_flux\n")
        for name, a, b in WINDOWS:
            for i in range(index(a), index(b) + 1):
                f.write(f"{name},{START + STEP * i:.4f},{flux[i]:.4f}\n")
    check(path, "extract/windows.csv")
    print(n, "rows in atlas.csv")


def check(path, name):
    digest = hashlib.sha256(open(path, "rb").read()).hexdigest()
    sums = os.path.join(HERE, "SHA256SUMS")
    old = {}
    if os.path.exists(sums):
        old = {n: h for h, n in (ln.split() for ln in open(sums) if ln.strip())}
    if name in old:
        print(f"{name} is as before" if old[name] == digest else
              f"{name} changed: SHA-256 {digest}, before {old[name]}; check the atlas")
    else:
        with open(sums, "a") as f:
            f.write(f"{digest}  {name}\n")


if __name__ == "__main__":
    main()
