"""Fetch the strain data behind Fig. 1 of the discovery paper of GW150914, the first gravitational wave seen, for
the strain plot of A1 Chapter 9, and keep a small extract.

Source, fetched on 2026-12-23: the Gravitational Wave Open Science Center (GWOSC), event page
https://gwosc.org/events/GW150914/ ("Data released under a CC BY 4.0 License"), section "P150914", the text files
behind Fig. 1 of B. P. Abbott et al. (LIGO Scientific Collaboration and Virgo Collaboration), "Observation of
Gravitational Waves from a Binary Black Hole Merger", Phys. Rev. Lett. 116, 061102 (2016):

    https://gwosc.org/GW150914data/P150914/fig1-observed-H.txt   (top row of Fig. 1, LIGO Hanford, H1)
    https://gwosc.org/GW150914data/P150914/fig1-observed-L.txt   (top row, LIGO Livingston, L1)
    https://gwosc.org/GW150914data/P150914/fig1-waveform-H.txt   (second row, numerical relativity waveform, H1)
    https://gwosc.org/GW150914data/P150914/fig1-waveform-L.txt   (second row, the same for L1)

Each file has a comment line "# time (seconds)  strain * 1.e21" and two columns: time in seconds after
2015-09-14 09:50:45 UTC, and strain in units of 1e-21. The caption of Fig. 1 (on the event page): all series are
filtered with a 35-350 Hz band-pass filter and band-reject filters at instrumental lines; "GW150914 arrived first
at L1 and 6.9 (+0.5 -0.4) ms later at H1"; the waveform is "a numerical relativity waveform for a system with
parameters consistent with those recovered from GW150914".

The observed files are sampled at 16384 Hz (step 2^-14 s) from 0.25 s to 0.4599609375 s on one grid; the two
waveform files are sampled at the same rate on grids shifted by a fraction of a step. The extract keeps every 4th
sample (4096 Hz), which is still more than 10 samples per period at 350 Hz; no value is changed. The script also
checks that the event page still carries the CC BY 4.0 sentence, and prints the largest |strain| of each series.

Run: python fetch.py  (standard library only; the cache is $XDG_CACHE_HOME/physics3/gw150914)
"""
import csv
import hashlib
import os
import re
import socket
import time
import urllib.request

BASE = "https://gwosc.org/GW150914data/P150914/"
FILES = {
    "fig1-observed-H.txt": "3ce5475160fd6b39c41205c2055bfaf4e507981721a2eb4c5df0c99e2fa48d94",
    "fig1-observed-L.txt": "dc41302512f3e28336680030a255cc1f4fb3ec43ea5267cc044c9015051ecd85",
    "fig1-waveform-H.txt": "720a2ae7d4d0cfbe3af29ed42d1450ec8f312e4ec15e7fd1df80d5a3ca134c97",
    "fig1-waveform-L.txt": "35615f652c9dda90a947ccf2c6e97835dd784b563ded5ebe4d6810de09db6e0c",
}
PAGE = "https://gwosc.org/events/GW150914/"
STEP = 4
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "gw150914")
EXTRACT = os.path.join(HERE, "extract")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}

# Where IPv6 does not work, urllib waits for its time-out before it tries IPv4. So try IPv4 first.
_getaddrinfo = socket.getaddrinfo
socket.getaddrinfo = lambda *a, **k: sorted(_getaddrinfo(*a, **k), key=lambda x: x[0] != socket.AF_INET)


def download(url: str) -> bytes:
    for attempt in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
                return r.read()
        except OSError:
            if attempt == 4:
                raise
        time.sleep(10 * (attempt + 1))
    raise OSError(url)


def get(name: str, sha: str) -> bytes:
    path = os.path.join(RAW, name)
    if not os.path.exists(path):
        data = download(BASE + name)
        with open(path, "wb") as f:
            f.write(data)
    data = open(path, "rb").read()
    got = hashlib.sha256(data).hexdigest()
    assert got == sha, f"{name}: SHA-256 {got}, expected {sha}"
    return data


def series(name: str) -> tuple[list[str], list[str]]:
    lines = get(name, FILES[name]).decode("ascii").splitlines()
    assert re.fullmatch(r"# time \(seconds\)\s+strain \* 1\.e21", lines[0].strip()), lines[0]
    t, h = zip(*(line.split() for line in lines[1:] if line.strip()))
    dt = [float(b) - float(a) for a, b in zip(t, t[1:])]
    assert all(abs(d - 2 ** -14) < 1e-9 for d in dt), name
    return list(t), list(h)


def main():
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(EXTRACT, exist_ok=True)
    page = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", download(PAGE).decode("utf-8")))
    assert "Data released under a CC BY 4.0 License" in page, "licence sentence not found on the event page"
    assert "arrived first at L1 and 6.9 (+0.5 -0.4) ms later at H1" in page
    th, h = series("fig1-observed-H.txt")
    tl, l = series("fig1-observed-L.txt")
    assert th == tl and len(th) == 3441 and float(th[0]) == 0.25, (len(th), len(tl))
    with open(os.path.join(EXTRACT, "gw150914-observed.csv"), "w", newline="") as f:
        f.write("# GW150914, Fig. 1 of Abbott et al. 2016 (PRL 116, 061102), from GWOSC (CC BY 4.0); "
                "time after 2015-09-14 09:50:45 UTC, strain in 1e-21, 35-350 Hz band-pass; every 4th sample\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["t_s", "h1_strain_e21", "l1_strain_e21"])
        for i in range(0, len(th), STEP):
            w.writerow([th[i], h[i], l[i]])
    tw, hw = series("fig1-waveform-H.txt")
    twl, lw = series("fig1-waveform-L.txt")
    n = min(len(tw), len(twl))
    with open(os.path.join(EXTRACT, "gw150914-waveform.csv"), "w", newline="") as f:
        f.write("# GW150914, numerical relativity waveform of Fig. 1 of Abbott et al. 2016, from GWOSC (CC BY 4.0); "
                "the H1 and L1 series have their own times; strain in 1e-21; every 4th sample\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["t_h1_s", "h1_strain_e21", "t_l1_s", "l1_strain_e21"])
        for i in range(0, n, STEP):
            w.writerow([tw[i], hw[i], twl[i], lw[i]])
    for name, t, s in (("observed H1", th, h), ("observed L1", tl, l), ("waveform H1", tw, hw),
                       ("waveform L1", twl, lw)):
        k = max(range(len(s)), key=lambda i: abs(float(s[i])))
        print(f"{name}: largest |strain| {abs(float(s[k])):.3f}e-21 at t = {float(t[k]):.4f} s")
    out = sorted(os.listdir(EXTRACT))
    sums = os.path.join(HERE, "SHA256SUMS")
    new = "".join(f"{hashlib.sha256(open(os.path.join(EXTRACT, p), 'rb').read()).hexdigest()}  extract/{p}\n"
                  for p in out)
    if os.path.exists(sums):
        old = open(sums).read()
        print("the extract is as before" if old == new else f"a checksum changed:\nnow\n{new}before\n{old}")
    else:
        with open(sums, "w") as f:
            f.write(new)


if __name__ == "__main__":
    main()
