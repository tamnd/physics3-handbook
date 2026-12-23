"""Fetch the classical Cepheids of the Milky Way that calibrate the period-luminosity law in the V band with Gaia
DR3 parallaxes, and the Gaia light curve of one of them (Z Lac), for A1 Chapter 11.

Sources, all through VizieR (the CfA mirror first, then CDS), fetched on 2026-12-23:
1. J/A+A/672/A85/table7: Cruz Reyes and Anderson (2023), A&A 672, A85, Table 7, "Field cepheids used for the
   calibration of the Leavitt Law in different photometric bands": name, period, Gaia DR3 source id, Gaia DR3
   parallax, and the parallax with the offset correction of Lindegren et al. (2021) (column plxCorr), and a flag
   for each band (V = "Y" when the V magnitude was used in their fit). Query:
   -source=J/A+A/672/A85/table7&-out.all&-out.max=9999
2. J/A+A/619/A8/table1: Groenewegen (2018), A&A 619, A8, Table 1: name, type (DCEP for a fundamental-mode classical
   Cepheid), period, the mean V magnitude and the colour excess E(B-V) with its error. Cruz Reyes and Anderson take
   their V magnitudes and reddenings from this table (their Section 4.1). Query:
   -source=J/A+A/619/A8/table1&-out=Name,Type,Period,Vmag,E(B-V),e_E(B-V)&-out.max=9999
3. I/355/gaiadr3 (Gaia DR3), one query per star by its source id: the parallax error and RUWE. Query:
   -source=I/355/gaiadr3&-out=Source,Plx,e_Plx,RUWE,Gmag&Source=<id>
4. I/358/vcep (Gaia DR3 vari_cepheid) and I/355/epphot (Gaia DR3 epoch photometry) for Z Lac, Gaia DR3
   2007201567928631296: the period PF, the mode, and the G, BP and RP magnitude of each transit. Queries:
   -source=I/358/vcep&-out=Source,PF,e_PF,Gmagavg,BPmagavg,RPmagavg,ptpG,ModeClass,Class&Source=<id>
   -source=I/355/epphot&-out=Source,TimeG,Gmag,TimeBP,BPmag,TimeRP,RPmag&Source=<id>

Selection for cepheids-pl.csv: the rows of source 1 with V = "Y", matched by name to a row of source 2 of type DCEP
that has a V magnitude and an E(B-V) (names compared without spaces and with V0339 written as V339). All matched
rows are kept, and the figure applies the cut plx_corr / e_plx >= 10. The script prints the fit of
M_V = a + b (log10 P - 1) for that cut, with M_V = V - 3.1 E(B-V) + 5 log10(plx_corr / 1 mas) - 10, as a check.

Run: python fetch.py  (standard library only; the cache is $XDG_CACHE_HOME/physics3/cepheids-gaia)
"""
import csv
import hashlib
import math
import os
import socket
import sys
import time
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "cepheids-gaia")
EXTRACT = os.path.join(HERE, "extract")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}
VIZIER = ["https://vizier.cfa.harvard.edu/viz-bin/asu-tsv", "https://vizier.cds.unistra.fr/viz-bin/asu-tsv"]
Q_CR = "-source=J/A+A/672/A85/table7&-out.all&-out.max=9999"
Q_GR = "-source=J/A+A/619/A8/table1&-out=Name,Type,Period,Vmag,E(B-V),e_E(B-V)&-out.max=9999"
Q_GAIA = "-source=I/355/gaiadr3&-out=Source,Plx,e_Plx,RUWE,Gmag&Source={}"
Q_VCEP = "-source=I/358/vcep&-out=Source,PF,e_PF,Gmagavg,BPmagavg,RPmagavg,ptpG,ModeClass,Class&Source={}"
Q_EP = "-source=I/355/epphot&-out=Source,TimeG,Gmag,TimeBP,BPmag,TimeRP,RPmag&Source={}"
ZLAC = "2007201567928631296"
R_V = 3.1
CUT = 10.0

# Where IPv6 does not work, urllib waits for its time-out before it tries IPv4. So try IPv4 first.
_getaddrinfo = socket.getaddrinfo
socket.getaddrinfo = lambda *a, **k: sorted(_getaddrinfo(*a, **k), key=lambda x: x[0] != socket.AF_INET)


def download(url: str) -> bytes:
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
                return r.read()
        except (urllib.error.HTTPError, OSError):
            if attempt == 3:
                raise
        time.sleep(5 * (attempt + 1))
    raise OSError(url)


def vizier(query: str, name: str) -> list[dict]:
    """Rows of a VizieR asu-tsv answer, as dicts of stripped strings; cached in RAW under name."""
    path = os.path.join(RAW, name)
    if not os.path.exists(path):
        for attempt in range(6):
            base = VIZIER[attempt % 2]
            try:
                data = download(base + "?" + query.replace("+", "%2B"))
            except OSError:
                continue
            if b"STDB_ERR" not in data and b"no connection" not in data:
                break
            time.sleep(10)
        else:
            sys.exit(f"no answer for {name}")
        with open(path, "wb") as f:
            f.write(data)
    lines = [ln for ln in open(path, encoding="utf-8").read().splitlines() if ln and not ln.startswith("#")]
    head = [h.strip() for h in lines[0].split("\t")]
    rows = []
    for ln in lines[3:]:
        p = [v.strip() for v in ln.split("\t")]
        if len(p) == len(head):
            rows.append(dict(zip(head, p)))
    return rows


def key(name: str) -> str:
    k = name.replace(" ", "")
    if k.startswith("V0"):
        k = "V" + k[2:]
    return k


def fit(x: list[float], y: list[float], w: list[float]) -> tuple[float, float, float, float]:
    """Weighted least squares y = a + b x; returns a, b and their standard errors (from the weights)."""
    sw = sum(w)
    sx = sum(wi * xi for wi, xi in zip(w, x))
    sy = sum(wi * yi for wi, yi in zip(w, y))
    sxx = sum(wi * xi * xi for wi, xi in zip(w, x))
    sxy = sum(wi * xi * yi for wi, xi, yi in zip(w, x, y))
    d = sw * sxx - sx * sx
    a = (sxx * sy - sx * sxy) / d
    b = (sw * sxy - sx * sy) / d
    return a, b, math.sqrt(sxx / d), math.sqrt(sw / d)


def write(name: str, cols: list[str], rows: list[list], comment: str) -> None:
    with open(os.path.join(EXTRACT, name), "w", newline="") as fh:
        fh.write(f"# {comment}\n")
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(cols)
        w.writerows(rows)


def main() -> None:
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(EXTRACT, exist_ok=True)
    cr = vizier(Q_CR, "cruzreyes2023-table7.tsv")
    gr = {key(r["Name"]): r for r in vizier(Q_GR, "groenewegen2018-table1.tsv")}
    print(f"Cruz Reyes and Anderson Table 7: {len(cr)} rows; Groenewegen Table 1: {len(gr)} rows")
    rows, missing = [], []
    for r in cr:
        if r["V"] != "Y":
            continue
        g = gr.get(key(r["Cepheid"]))
        if g is None or g["Type"] != "DCEP" or not g["Vmag"] or not g["E(B-V)"]:
            missing.append(r["Cepheid"])
            continue
        gaia = vizier(Q_GAIA.format(r["GaiaDR3"]), f"gaia-{r['GaiaDR3']}.tsv")
        if len(gaia) != 1:
            sys.exit(f"{r['Cepheid']}: Gaia DR3 {r['GaiaDR3']} not found")
        gaia = gaia[0]
        if abs(float(gaia["Plx"]) - float(r["plx"])) > 0.0006:
            sys.exit(f"{r['Cepheid']}: the parallax of Gaia DR3 and of Table 7 differ")
        per = float(r["Per"])
        rows.append([r["Cepheid"], f"{per:.4f}", r["GaiaDR3"], gaia["Plx"], r["plxCorr"], gaia["e_Plx"],
                     gaia["RUWE"], gaia["Gmag"], g["Vmag"], g["E(B-V)"], g["e_E(B-V)"]])
    print(f"V flag and matched as DCEP: {len(rows)}; not matched or not DCEP: {len(missing)} {missing}")
    cols = ["name", "period_d", "gaia_dr3", "plx_mas", "plx_corr_mas", "e_plx_mas", "ruwe", "gmag", "vmag", "ebv",
            "e_ebv"]
    write("cepheids-pl.csv", cols, rows,
          "Milky Way classical Cepheids (fundamental mode): Cruz Reyes and Anderson (2023) Table 7 with V = Y, "
          "V and E(B-V) of Groenewegen (2018) Table 1, parallax error and RUWE of Gaia DR3; parallaxes in mas")

    x, y, w = [], [], []
    for r in rows:
        plx, e = float(r[4]), float(r[5])
        if plx / e < CUT:
            continue
        mv = float(r[8]) - R_V * float(r[9]) + 5 * math.log10(plx) - 10
        sig = 5 / math.log(10) * e / plx
        x.append(math.log10(float(r[1])) - 1)
        y.append(mv)
        w.append(1 / (sig * sig + 0.1 ** 2))
    a, b, ea, eb = fit(x, y, w)
    res = [yi - a - b * xi for xi, yi in zip(x, y)]
    rms = math.sqrt(sum(t * t for t in res) / len(res))
    print(f"fit of {len(x)} stars with plx_corr/e_plx >= {CUT:g} (weights 1/(sigma^2 + 0.1^2)): "
          f"M_V = {a:.3f} (+-{ea:.3f}) + {b:.3f} (+-{eb:.3f}) (log P - 1), rms {rms:.3f} mag")

    v = vizier(Q_VCEP.format(ZLAC), f"vcep-{ZLAC}.tsv")
    if len(v) != 1 or v[0]["ModeClass"] != "FUNDAMENTAL" or v[0]["Class"] != "DCEP":
        sys.exit("Z Lac: not a fundamental-mode DCEP in Gaia DR3 vari_cepheid")
    v = v[0]
    ep = vizier(Q_EP.format(ZLAC), f"epphot-{ZLAC}.tsv")
    lc = [[e["TimeG"], e["Gmag"], e["TimeBP"], e["BPmag"], e["TimeRP"], e["RPmag"]] for e in ep if e["TimeG"]]
    lc.sort(key=lambda t: float(t[0]))
    write("zlac-gaia-epochs.csv", ["time_g", "gmag", "time_bp", "bpmag", "time_rp", "rpmag"], lc,
          f"Z Lac, Gaia DR3 {ZLAC}, epoch photometry (I/355/epphot); times in days, JD - 2455197.5; "
          f"Gaia DR3 vari_cepheid: PF = {v['PF']} +- {v['e_PF']} d, mean G {v['Gmagavg']}, BP {v['BPmagavg']}, "
          f"RP {v['RPmagavg']}, peak-to-peak G {v['ptpG']}, {v['ModeClass']} {v['Class']}")
    print(f"Z Lac: {len(lc)} transits, PF {v['PF']} d, peak-to-peak G {v['ptpG']} mag")

    sums = os.path.join(HERE, "SHA256SUMS")
    new = "".join(f"{hashlib.sha256(open(os.path.join(EXTRACT, p), 'rb').read()).hexdigest()}  extract/{p}\n"
                  for p in sorted(["cepheids-pl.csv", "zlac-gaia-epochs.csv"]))
    if os.path.exists(sums):
        old = open(sums).read()
        print("the extract is as before" if old == new else f"a checksum changed:\nnow\n{new}before\n{old}")
    else:
        with open(sums, "w") as fh:
            fh.write(new)


if __name__ == "__main__":
    main()
