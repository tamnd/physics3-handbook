"""Fetch the periods P and the period derivatives dP/dt of the known pulsars from the ATNF Pulsar Catalogue, for the
P against Pdot diagram of A1 Chapter 9 (fig:die-ppdot).

Source, fetched on 2026-12-23:
   The ATNF Pulsar Catalogue, version 2.9.0 (R. N. Manchester, G. B. Hobbs, A. Teoh and M. Hobbs, The Astronomical
   Journal 129, 1993-2006 (2005); https://www.atnf.csiro.au/research/pulsar/psrcat), from its archive of releases,
   https://www.atnf.csiro.au/research/pulsar/psrcat/downloads/psrcat_pkg.v2.9.0.tar.gz. The package holds the
   program psrcat and the public database psrcat.db (4503 pulsars). A fixed release is read, not the latest
   package, so that the script checks the SHA-256 of the archive.

What the script does (standard library only):
- Reads psrcat.db from the archive in memory; it does not unpack the archive and runs none of its code.
- The database has one block for each pulsar, ended by a line that starts with '@'. A line holds a parameter name,
  its value, its uncertainty in the last digits and a reference. The script keeps PSRJ (the name), and P0 and P1
  (the period in s and its derivative, a pure number) or F0 and F1 (the frequency in Hz and its derivative in Hz/s).
  Where the block gives F0 and F1, P = 1/F0 and dP/dt = -F1/F0^2, the same conversion that psrcat makes.
- Keeps each pulsar that has both a period and a period derivative, also those with dP/dt < 0 (pulsars in globular
  clusters, whose acceleration in the cluster changes the period that we see); the figure leaves those out.
- Writes extract/pulsars.csv with three columns: name (PSRJ), p_s (P in seconds, ten significant figures) and pdot
  (dP/dt, a pure number, six significant figures), in the order of the database.
- Prints the number of pulsars and the Crab pulsar, PSR J0534+2200, with its characteristic age P/(2 dP/dt).

Run: python -I fetch.py  (the cache is $XDG_CACHE_HOME/physics3/atnf-pulsars)
"""
import csv
import hashlib
import io
import os
import socket
import tarfile
import time
import urllib.request

URL = "https://www.atnf.csiro.au/research/pulsar/psrcat/downloads/psrcat_pkg.v2.9.0.tar.gz"
NAME = "psrcat_pkg.v2.9.0.tar.gz"
SHA = "00310698cf681413273e92232d97cdb8f8a8b1cd2edcdcbafcc433cb89d45ccc"
MEMBER = "psrcat_tar/psrcat.db"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "atnf-pulsars")
EXTRACT = os.path.join(HERE, "extract")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}
YEAR = 365.25 * 86400.0

# Where IPv6 does not work, urllib waits for its time-out before it tries IPv4. So try IPv4 first.
_getaddrinfo = socket.getaddrinfo
socket.getaddrinfo = lambda *a, **k: sorted(_getaddrinfo(*a, **k), key=lambda x: x[0] != socket.AF_INET)


def get() -> bytes:
    os.makedirs(RAW, exist_ok=True)
    path = os.path.join(RAW, NAME)
    if not os.path.exists(path):
        for attempt in range(5):
            try:
                with urllib.request.urlopen(urllib.request.Request(URL, headers=UA), timeout=300) as r:
                    data = r.read()
                break
            except OSError:
                if attempt == 4:
                    raise
            time.sleep(10 * (attempt + 1))
        with open(path, "wb") as f:
            f.write(data)
    data = open(path, "rb").read()
    got = hashlib.sha256(data).hexdigest()
    assert got == SHA, f"{NAME}: SHA-256 {got}, expected {SHA}"
    return data


def blocks(text: str):
    """The pulsars of psrcat.db, each as a dict of parameter name to its value (the first field after the name)."""
    cur: dict[str, str] = {}
    for line in text.splitlines():
        if line.startswith("#") or not line.strip():
            continue
        if line.startswith("@"):
            if cur:
                yield cur
            cur = {}
            continue
        f = line.split()
        if len(f) >= 2 and f[0] not in cur:
            cur[f[0]] = f[1]
    if cur:
        yield cur


def main():
    with tarfile.open(fileobj=io.BytesIO(get()), mode="r:gz") as t:
        text = t.extractfile(MEMBER).read().decode("latin-1")
    assert text.startswith("#CATALOGUE 2.9.0"), text[:40]
    rows, n = [], 0
    for b in blocks(text):
        n += 1
        if "F0" in b and "F1" in b:
            f0, f1 = float(b["F0"]), float(b["F1"])
            p, pdot = 1.0 / f0, -f1 / (f0 * f0)
        elif "P0" in b and "P1" in b:
            p, pdot = float(b["P0"]), float(b["P1"])
        else:
            continue
        rows.append((b["PSRJ"], f"{p:.10g}", f"{pdot:.6g}"))
    assert n == 4503, n
    os.makedirs(EXTRACT, exist_ok=True)
    out = os.path.join(EXTRACT, "pulsars.csv")
    with open(out, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["name", "p_s", "pdot"])
        w.writerows(rows)
    pos = [r for r in rows if float(r[2]) > 0]
    print(f"{n} pulsars in the catalogue; {len(rows)} with P and dP/dt, {len(pos)} of them with dP/dt > 0")
    crab = [r for r in rows if r[0] == "J0534+2200"][0]
    p, pdot = float(crab[1]), float(crab[2])
    print(f"Crab J0534+2200: P = {p * 1e3:.5f} ms, dP/dt = {pdot:.5e}, P/(2 dP/dt) = {p / (2 * pdot) / YEAR:.0f} yr")
    new = f"{hashlib.sha256(open(out, 'rb').read()).hexdigest()}  extract/pulsars.csv\n"
    sums = os.path.join(HERE, "SHA256SUMS")
    if os.path.exists(sums):
        old = open(sums).read()
        print("the extract is as before" if old == new else f"a checksum changed:\nnow\n{new}before\n{old}")
    else:
        with open(sums, "w") as f:
            f.write(new)


if __name__ == "__main__":
    main()
