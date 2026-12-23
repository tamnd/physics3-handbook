"""Fetch the galaxies of the Hubble-law lab of A1 Chapter 11: SDSS spectra of galaxies whose distances come from
a type Ia supernova that went off in them, and so do not depend on the redshift.

Sources, fetched on 2026-12-23:
1. Cosmicflows-4 (Tully et al. 2023, ApJ 944, 94), table 2 in VizieR (J/ApJ/944/94/table2), from the mirror
   https://vizier.cfa.harvard.edu/viz-bin/asu-tsv: the galaxies with a distance modulus from a type Ia supernova
   (DMsnIa > 0), with 110 <= RA <= 260 deg, -5 <= Dec <= 70 deg and 1000 <= Vcmb <= 20000 km/s.
2. The SQL search of SkyServer DR18, https://skyserver.sdss.org/dr18/SkyServerWS/SearchTools/SqlSearch: the
   galaxies of the legacy survey (survey = 'sdss') with a good redshift (zWarning = 0, the primary spectrum), with
   0.003 <= z <= 0.07 in the same box of sky.
3. HyperLEDA in VizieR (VII/237): the names of the chosen galaxies, by their PGC number.
4. The spectra, from the Science Archive Server of DR18:
   https://dr18.sdss.org/sas/dr18/spectro/sdss/redux/26/spectra/lite/<plate>/spec-<plate>-<mjd>-<fiber>.fits

Selection: a galaxy of source 1 and a spectrum of source 2 match if they lie within 1 arcsec. The spectrum must be
of class GALAXY with subclass STARFORMING or STARBURST (so that its H-alpha line is bright), and the supernova
distance must have an uncertainty of at most 0.15 mag. The distance d = 10^(DMsnIa/5 - 5) Mpc is cut into bins of
20 Mpc from 40 to 260 Mpc, and in each bin the galaxy with the smallest uncertainty is kept (then the smallest
separation, then the smallest PGC number). Below 40 Mpc the peculiar velocities of a few hundred km/s are a large
part of the velocity, so the lab starts there.

Extracts:
- galaxies.csv: one row per galaxy (columns in CITATION.md).
- spectra/spec-<plate>-<mjd>-<fiber>.csv: the spectrum from 3800 to 7200 Angstrom, with the wavelength in vacuum
  (Angstrom, 2 decimals), the flux (1e-17 erg/s/cm^2/Angstrom, 3 decimals) and its uncertainty from the inverse
  variance (3 decimals; empty where the inverse variance is 0).

Run: python fetch.py  (standard library only; the cache is $XDG_CACHE_HOME/physics3/sdss-galaxies)
"""
import csv
import hashlib
import io
import math
import os
import socket
import struct
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "sdss-galaxies")
EXTRACT = os.path.join(HERE, "extract")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}
VIZIER = "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv"
Q_CF4 = ("-source=J/ApJ/944/94/table2&-out=PGC,Vcmb,DMsnIa,e_DMsnIa,RAJ2000,DEJ2000&-out.max=20000"
         "&Vcmb=1000..20000&DEJ2000=-5..70&RAJ2000=110..260&DMsnIa=>0")
Q_LEDA = "-source=VII/237/pgc&-out=PGC,ANames&-out.max=100&PGC={}"
SKY = "https://skyserver.sdss.org/dr18/SkyServerWS/SearchTools/SqlSearch"
Q_SDSS = ("SELECT plate, mjd, fiberID, ra, dec, z, zErr, subClass FROM SpecObj WHERE class = 'GALAXY' "
          "AND zWarning = 0 AND sciencePrimary = 1 AND survey = 'sdss' AND z BETWEEN 0.003 AND 0.07 "
          "AND ra BETWEEN 110 AND 260 AND dec BETWEEN -5 AND 70")
SAS = "https://dr18.sdss.org/sas/dr18/spectro/sdss/redux/26/spectra/lite/{p}/spec-{p}-{m}-{f:04d}.fits"
WMIN, WMAX = 3800.0, 7200.0

# Where IPv6 does not work, urllib waits for its time-out before it tries IPv4. So try IPv4 first.
_getaddrinfo = socket.getaddrinfo
socket.getaddrinfo = lambda *a, **k: sorted(_getaddrinfo(*a, **k), key=lambda x: x[0] != socket.AF_INET)


def download(url: str) -> bytes:
    for attempt in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=300) as r:
                return r.read()
        except (urllib.error.HTTPError, OSError):
            if attempt == 4:
                raise
        time.sleep(10 * (attempt + 1))
    raise OSError(url)


def cached(url: str, name: str) -> bytes:
    path = os.path.join(RAW, name)
    if not os.path.exists(path):
        data = download(url)
        with open(path, "wb") as f:
            f.write(data)
    return open(path, "rb").read()


def vizier(query: str, name: str) -> list[dict]:
    text = cached(VIZIER + "?" + query, name).decode("utf-8")
    lines = [ln for ln in text.splitlines() if ln and not ln.startswith("#")]
    head = lines[0].split("\t")
    return [dict(zip(head, ln.split("\t"))) for ln in lines[3:]]


def fits_table(data: bytes) -> dict[str, list[float]]:
    """The columns of the first binary-table extension of a FITS file (big-endian floats and integers)."""
    pos, hdu = 0, 0
    while True:
        cards = {}
        while True:
            block = data[pos:pos + 2880]
            pos += 2880
            end = False
            for i in range(36):
                card = block[80 * i:80 * i + 80].decode("ascii")
                key = card[:8].strip()
                if key == "END":
                    end = True
                    break
                if card[8:10] == "= ":
                    v = card[10:].split("/")[0].strip() if "'" not in card[10:] else card[10:].split("'")[1].strip()
                    cards[key] = v
            if end:
                break
        size = 1
        for k in range(1, int(cards.get("NAXIS", 0)) + 1):
            size *= int(cards[f"NAXIS{k}"])
        size = abs(int(cards.get("BITPIX", 8))) // 8 * size if int(cards.get("NAXIS", 0)) else 0
        if hdu == 1:
            break
        pos += (size + 2879) // 2880 * 2880
        hdu += 1
    width, nrow = int(cards["NAXIS1"]), int(cards["NAXIS2"])
    fmt, names = ">", []
    codes = {"E": "f", "D": "d", "J": "i", "I": "h", "K": "q", "B": "B"}
    for k in range(1, int(cards["TFIELDS"]) + 1):
        tf = cards[f"TFORM{k}"]
        n = int(tf[:-1] or 1)
        fmt += f"{n}{codes[tf[-1]]}"
        names.append(cards[f"TTYPE{k}"].lower())
    if struct.calcsize(fmt) != width:
        sys.exit("unexpected row width in a spectrum")
    cols = {n: [] for n in names}
    for r in range(nrow):
        vals = struct.unpack_from(fmt, data, pos + r * width)
        for n, v in zip(names, vals):
            cols[n].append(v)
    return cols


def main() -> None:
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(os.path.join(EXTRACT, "spectra"), exist_ok=True)
    cf4 = vizier(Q_CF4, "cf4-snia.tsv")
    text = cached(SKY + "?" + urllib.parse.urlencode({"cmd": Q_SDSS, "format": "csv"}), "sdss.csv").decode()
    lines = text.splitlines()
    if lines[0].strip() != "#Table1" or lines[1].strip() != "plate,mjd,fiberID,ra,dec,z,zErr,subClass":
        sys.exit("unexpected answer from SkyServer")
    grid: dict[tuple[int, int], list[list[str]]] = {}
    for r in csv.reader(io.StringIO("\n".join(lines[2:]))):
        if len(r) == 8:
            grid.setdefault((int(float(r[3]) * 20), int(float(r[4]) * 20)), []).append(r)
    cand = []
    for g in cf4:
        if not g["e_DMsnIa"].strip():
            continue
        ra, dec, dm, edm = float(g["RAJ2000"]), float(g["DEJ2000"]), float(g["DMsnIa"]), float(g["e_DMsnIa"])
        best = None
        for i in (-1, 0, 1):
            for j in (-1, 0, 1):
                for r in grid.get((int(ra * 20) + i, int(dec * 20) + j), []):
                    sep = 3600 * math.hypot((float(r[3]) - ra) * math.cos(math.radians(dec)), float(r[4]) - dec)
                    if sep < 1.0 and (best is None or sep < best[0]):
                        best = (sep, r)
        if best and best[1][7] in ("STARFORMING", "STARBURST") and edm <= 0.15:
            d = 10 ** (dm / 5 - 5)
            if 40 <= d < 260:
                cand.append((int((d - 40) // 20), edm, best[0], int(g["PGC"]), dm, d, best[1], g))
    chosen = {}
    for c in sorted(cand, key=lambda c: c[:4]):
        chosen.setdefault(c[0], c)
    chosen = [chosen[k] for k in sorted(chosen)]
    leda = vizier(Q_LEDA.format(",".join(str(c[3]) for c in chosen)), "leda-names.tsv")
    names = {int(r["PGC"]): r["ANames"].split()[0] if r["ANames"].strip() else "" for r in leda}
    rows, sums = [], ""
    for k, edm, sep, pgc, dm, d, s, g in chosen:
        plate, mjd, fiber = int(s[0]), int(s[1]), int(s[2])
        spec = f"spec-{plate:04d}-{mjd}-{fiber:04d}"
        cols = fits_table(cached(SAS.format(p=f"{plate:04d}", m=mjd, f=fiber), spec + ".fits"))
        out = []
        for ll, fl, iv in zip(cols["loglam"], cols["flux"], cols["ivar"]):
            w = 10 ** ll
            if WMIN <= w <= WMAX:
                out.append([f"{w:.2f}", f"{fl:.3f}", f"{1 / math.sqrt(iv):.3f}" if iv > 0 else ""])
        name = f"spectra/{spec}.csv"
        with open(os.path.join(EXTRACT, name), "w", newline="") as fh:
            fh.write(f"# SDSS DR18 spectrum {spec} of PGC {pgc}; vacuum wavelength in Angstrom; flux and its "
                     "uncertainty in 1e-17 erg/s/cm^2/Angstrom\n")
            w = csv.writer(fh, lineterminator="\n")
            w.writerow(["wave_a", "flux", "err"])
            w.writerows(out)
        sums += f"{hashlib.sha256(open(os.path.join(EXTRACT, name), 'rb').read()).hexdigest()}  extract/{name}\n"
        ed = d * math.log(10) / 5 * edm
        rows.append([pgc, names.get(pgc, ""), f"{float(s[3]):.5f}", f"{float(s[4]):.5f}", plate, mjd, fiber,
                     f"{float(s[5]):.6f}", f"{float(s[6]):.6f}", s[7], g["Vcmb"].strip(), f"{dm:.3f}", f"{edm:.2f}",
                     f"{d:.1f}", f"{ed:.1f}", f"{sep:.2f}"])
        print(f"PGC {pgc} {names.get(pgc, '')}: d = {d:.1f} +- {ed:.1f} Mpc, z = {float(s[5]):.5f}, {len(out)} pixels")
    name = "galaxies.csv"
    with open(os.path.join(EXTRACT, name), "w", newline="") as fh:
        fh.write("# Cosmicflows-4 SN Ia distances (Tully et al. 2023) and SDSS DR18 spectra (heliocentric z) of the "
                 "galaxies of the lab, one per bin of 20 Mpc from 40 to 260 Mpc\n")
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["pgc", "name", "ra", "dec", "plate", "mjd", "fiber", "z_sdss", "zerr_sdss", "subclass",
                    "vcmb_cf4", "dm_snia", "e_dm_snia", "d_mpc", "e_d_mpc", "sep_arcsec"])
        w.writerows(rows)
    sums = f"{hashlib.sha256(open(os.path.join(EXTRACT, name), 'rb').read()).hexdigest()}  extract/{name}\n" + sums
    print(f"{name}: {len(rows)} galaxies from {len(cand)} candidates")
    path = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(path):
        old = open(path).read()
        print("the extracts are as before" if old == sums else f"a checksum changed:\nnow\n{sums}before\n{old}")
    else:
        with open(path, "w") as fh:
            fh.write(sums)


if __name__ == "__main__":
    main()
