"""Fetch the transmission curves of the U, B, V, R and I bands of Bessell (1990) and of the G band of Gaia DR3, for the
figure a1-04-passbands of A1 Chapter 4.

Source: the Filter Profile Service of the Spanish Virtual Observatory (SVO FPS, Rodrigo et al.), filters
Generic/Bessell.U, .B, .V, .R and .I and GAIA/GAIA3.G, in the ASCII form (wavelength in angstrom, transmission).
Fetched on 2026-12-22. The five Bessell curves of the SVO are the curves of Table 2 of Bessell (1990), normalised to a
peak of 1; they agree to every digit with the copy of the same table in the package speclite. The G curve is the
passband of Gaia EDR3 and DR3 (Riello et al. 2021), from the page of ESA that the SVO names, with its own scale (the
response of the whole instrument, peak about 0.74).

The script also reads, from the VOTable of each filter, the pivot wavelength, the effective width (the integral of
the transmission over the wavelength), the zero point of the Vega system as a flux per frequency (Jy), and Fsun, the
flux per wavelength of the Sun at 1 au averaged over the band.

The extract writes the wavelength in nanometres. Run: python fetch.py  (standard library only). The cache is
$XDG_CACHE_HOME/physics3/passbands.
"""
import csv
import hashlib
import os
import re
import urllib.request

BASE = "https://svo2.cab.inta-csic.es/theory/fps/"
FILTERS = [("U", "Generic/Bessell.U"), ("B", "Generic/Bessell.B"), ("V", "Generic/Bessell.V"),
           ("R", "Generic/Bessell.R"), ("I", "Generic/Bessell.I"), ("G", "GAIA/GAIA3.G")]
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "passbands")
OUT = os.path.join(HERE, "extract", "passbands.csv")
META = os.path.join(HERE, "extract", "bands.csv")


def get(url: str, name: str) -> str:
    path = os.path.join(RAW, name)
    if not os.path.exists(path):
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    return open(path, encoding="utf-8").read()


def param(xml: str, name: str) -> float:
    m = re.search(r'<PARAM name="%s" value="([^"]+)"' % name, xml)
    return float(m.group(1))


def main():
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    rows, meta = [], []
    for band, fid in FILTERS:
        key = fid.replace("/", "_")
        text = get(BASE + "getdata.php?format=ascii&id=" + fid, key + ".txt")
        pts = [tuple(map(float, ln.split())) for ln in text.splitlines() if ln.strip()]
        assert len(pts) > 15 and all(t >= 0 for _, t in pts), (fid, len(pts))
        rows += [(band, f"{lam / 10:.1f}", f"{t:.6g}") for lam, t in pts]
        xml = get(BASE + "fps.php?ID=" + fid, key + ".xml")
        assert param(xml, "ZeroPoint") > 0 and "Vega" in xml
        meta.append((band, fid, f"{param(xml, 'WavelengthPivot') / 10:.1f}", f"{param(xml, 'WidthEff') / 10:.1f}",
                     f"{param(xml, 'ZeroPoint'):.1f}", f"{param(xml, 'Fsun') * 0.01:.4f}"))
    with open(OUT, "w", newline="") as f:
        f.write("# Bessell (1990) UBVRI and Gaia DR3 G passbands from the SVO Filter Profile Service, by"
                " data/A1/passbands/fetch.py; wavelength in nm\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["band", "wavelength_nm", "transmission"])
        w.writerows(rows)
    with open(META, "w", newline="") as f:
        f.write("# pivot wavelength and effective width in nm, zero point of the Vega system in Jy, and the mean flux"
                " of the Sun at 1 au per nm at the band (Fsun of the SVO, W m^-2 nm^-1), from the SVO\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["band", "svo_id", "pivot_nm", "width_eff_nm", "zero_point_jy", "fsun_w_m2_nm"])
        w.writerows(meta)
    lines = []
    for p in (OUT, META):
        lines.append(f"{hashlib.sha256(open(p, 'rb').read()).hexdigest()}  extract/{os.path.basename(p)}\n")
    sums = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(sums):
        print("the extract is as before" if open(sums).read() == "".join(lines) else
              "the extract changed; check the curves of the SVO")
    else:
        open(sums, "w").write("".join(lines))
    print(f"{len(rows)} points in {len(FILTERS)} bands")


if __name__ == "__main__":
    main()
