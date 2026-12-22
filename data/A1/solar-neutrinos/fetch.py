"""Build the predicted solar neutrino spectrum of the B16-GS98 standard solar model for A1 Chapter 7, and set the
results of the first solar neutrino experiments beside the predictions of that model.

Sources, fetched on 2026-12-22:
1. The shapes of the spectra, from the LaTeX sources on arXiv of the papers that publish them
   (J. N. Bahcall's site www.sns.ias.edu/~jnb, which also had them, answered 403 to every request):
   - pp, 13N, 15O and 17F: the tables of these spectra in Bahcall 1997 (PRC 56, 3391; hep-ph/9710491; tables 7 to
     10 of the arXiv source), https://arxiv.org/e-print/hep-ph/9710491, which also gives the gallium cross sections
     (table 6 of the source, "Neutrino Absorption Cross Sections for Standard Energy spectra"), the solar 7Be line
     energies and the pep line energy (equations labelled q7bestrong, q7beweak and pepsunq).
   - 8B: the table "The neutrino spectrum of 8B and its uncertainties" (table 4 of the arXiv source) of
     Winter et al. 2006 (PRC 73, 025503; nucl-ex/0406019), https://arxiv.org/e-print/nucl-ex/0406019
   - hep: Bahcall's tabulation as copied into PEANUTS (Data/hep_shape.csv, commit d41ee99), whose header cites
     Bahcall 1997: https://raw.githubusercontent.com/michelelucente/PEANUTS/d41ee993105f8873d65302533ec810df7edbc53f/Data/hep_shape.csv
   - PEANUTS's copies of the pp and the Winter 8B spectrum (pp_shape.csv, 8B_shape_Winter_et_al.csv, same commit),
     used only to check the tables read from the papers.
2. The fluxes, B16-GS98 (Vinyoles et al. 2017, ApJ 835, 202), from fluxes_b16.dat of PEANUTS (same commit); see
   ../ssm-profile, which checks them against the paper.
3. For the predicted chlorine rate: the chlorine rate of each source in BP00 (Bahcall, Pinsonneault and Basu 2001,
   ApJ 555, 990; table 7 of the arXiv source of astro-ph/0010346), https://arxiv.org/e-print/astro-ph/0010346, scaled by the ratio of
   the B16 flux to the BP00 flux. The rate per neutrino of each source is the same in both, so this is the B16 rate
   with the chlorine cross sections of Bahcall et al. 1996 that BP00 used.
4. For a second prediction: "Standard Solar Model Predictions: measurable quantities" (table 6 of the arXiv
   source) of Bahcall, Serenelli and Basu 2006 (ApJS 165, 400; astro-ph/0511337), model
   BS05(OP) with GS98 abundances: https://arxiv.org/e-print/astro-ph/0511337
5. The energy alpha left in the Sun per neutrino and the mean neutrino energies of Bahcall 2002 (PRC 65, 025801,
   Table I; hep-ph/0108148), https://arxiv.org/e-print/hep-ph/0108148, to check the spectra.
6. The measured rates and fluxes, typed from the papers into solar-neutrino-experiments-typed.csv (in this folder;
   see CITATION.md for where each number was checked).

What the script does (standard library only):
- Checks the SHA-256 of every file; reads the tables out of the LaTeX; checks that each table has an even step
  (the one its caption gives) and ends at zero, that each spectrum integrates to 1 per MeV, that its mean energy
  agrees with Bahcall 2002, and that the pp and 8B tables are the same as the PEANUTS copies.
- Checks the gallium cross sections against BP00: sigma times the BP00 flux must give the BP00 gallium rate of each
  source to 3 percent (13N gives 3.31 for 3.4 SNU and pep 2.86 for 2.8; the others agree to the rounding).
- extract/solar-neutrino-spectrum.csv: for pp, 8B, hep, 13N, 15O and 17F, the energy, the shape P(E) per MeV,
  and the flux per MeV at 1 au, Phi(B16) P(E). A row E = 0, P = 0 is added at the start of each; hep is every
  tenth row of the 1000 rows of its table, with the endpoint. The 8B rows also give the 1-sigma change of P of
  Winter et al. (signed, as in the table: the shape shifts, its integral stays 1).
- extract/solar-neutrino-lines.csv: the 7Be and pep lines, with energies in the laboratory and in the Sun, the
  share of each 7Be line and the B16 flux.
- extract/solar-neutrino-experiments.csv: the typed results with the B16-GS98 prediction in the same unit (flux
  error only; the cross-section errors are larger), the ratio measured / predicted, and the BS05(OP) prediction.
- Prints the checks, the rates by source, the ratios and some numbers for the text.

Run: python fetch.py  (the cache is $XDG_CACHE_HOME/physics3/solar-neutrinos)
"""
import csv
import gzip
import hashlib
import io
import math
import os
import re
import socket
import tarfile
import time
import urllib.error
import urllib.request

PEANUTS = "https://raw.githubusercontent.com/michelelucente/PEANUTS/d41ee993105f8873d65302533ec810df7edbc53f/Data/"
ARXIV = "https://arxiv.org/e-print/"
FILES = {  # name: (url, sha256, file inside the e-print)
    "bahcall1997": (ARXIV + "hep-ph/9710491", "1c4e7cb36de0077168142e5c8e36080eae7d4f8da03a69c353ec1b68214204e2",
                    "paper.tex"),
    "winter2006": (ARXIV + "nucl-ex/0406019", "b76c8765032a367ffb1b8fdf36e543179878e10b3eaaced372d1766f37a76a47",
                   "PRC.tex"),
    "bahcall2001": (ARXIV + "astro-ph/0010346", "579253158fe8281dd349aa99656c715b0d66ca62fa4b35abdc49f52089e0ab77",
                    "paper.tex"),
    "bahcall2002": (ARXIV + "hep-ph/0108148", "70739c337a49a94ece887419c45faa7fb3897b5bb8bacc2cf78396078d701292", None),
    "bahcall2006": (ARXIV + "astro-ph/0511337", "c7ac885f88e4f77ba05b555c31ec321a3af3e175fcf4a5a6eadd9c921b891dff",
                    "paper.tex"),
    "hep": (PEANUTS + "hep_shape.csv", "fa6a0be815789156cca52e2481f252325e937f7246768e16795c3d5d0cc413e0", None),
    "pp-peanuts": (PEANUTS + "pp_shape.csv", "bf17483dec74456d58c2ea64473c11b7312b51c75efa02e52c735e0869733559", None),
    "8B-peanuts": (PEANUTS + "8B_shape_Winter_et_al.csv",
                   "121218e5af821d93fd30f8276fb2d15225ebd460a67d41976da5e5b7e22993ce", None),
    "fluxes": (PEANUTS + "fluxes_b16.dat", "20ce71e5f5a84876f26a727e64eefc4789bd7400cbca88b58bb798f5939703f2", None),
}
HERE = os.path.dirname(os.path.abspath(__file__))
TYPED = os.path.join(HERE, "solar-neutrino-experiments-typed.csv")
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "solar-neutrinos")
EXTRACT = os.path.join(HERE, "extract")
UA = {"User-Agent": "physics3-handbook-data/1.0"}

AU = 1.495978707e13  # cm
KINDS = ["pp", "pep", "hep", "7Be", "8B", "13N", "15O", "17F"]
UNIT = {"pp": 1e10, "pep": 1e8, "hep": 1e3, "7Be": 1e9, "8B": 1e6, "13N": 1e8, "15O": 1e8, "17F": 1e6}
# BP00 (Bahcall, Pinsonneault and Basu 2001, table 7 of the arXiv source): flux (cm^-2 s^-1) and the chlorine and gallium rates (SNU).
BP00 = {"pp": (5.95e10, 0.0, 69.7), "pep": (1.40e8, 0.22, 2.8), "hep": (9.3e3, 0.04, 0.1),
        "7Be": (4.77e9, 1.15, 34.2), "8B": (5.05e6, 5.76, 12.1), "13N": (5.48e8, 0.09, 3.4),
        "15O": (4.80e8, 0.33, 5.5), "17F": (5.63e6, 0.0, 0.1)}
BP00_TEX = ["pp&$5.95 \\left(1.00^{+0.01}_{-0.01}\\right)$&0.0&69.7&0.0 \\\\",
            "pep&$1.40 \\times 10^{-2}\\left(1.00^{+0.015}_{-0.015}\\right)$&0.22&2.8&9.2 \\\\",
            "hep&$9.3 \\times 10^{-7}$&0.04&0.1&0.1 \\\\", "10^{-1}\\left(1.00^{+0.10}_{-0.10}\\right)$&1.15&34.2&9.1 \\\\",
            "10^{-4}\\left(1.00^{+0.20}_{-0.16}\\right)$&5.76&12.1&19.7", "${\\rm ^7Be}$&$4.77 \\times",
            "${\\rm ^8B}$&$5.05 \\times", "${\\rm ^{13}N}$&$5.48 \\times", "${\\rm ^{15}O}$&$4.80 \\times",
            "${\\rm ^{17}F}$&$5.63 \\times", "10^{-2}\\left(1.00^{+0.21}_{-0.17}\\right)$&0.09&3.4&2.3 \\\\",
            "10^{-2}\\left(1.00^{+0.25}_{-0.19}\\right)$&0.33&5.5&11.8 \\\\",
            "10^{-4}\\left(1.00^{+0.25}_{-0.25}\\right)$&0.0&0.1&0.1 \\\\",
            "Total&&$7.6^{+1.3}_{-1.1}$&$128^{+9}_{-7}$&$52.3^{+6.5}_{-6.0}$"]
# Bahcall, Serenelli and Basu 2006, table 6 of the arXiv source, BS05(OP) (GS98 abundances): Cl, Ga, 8B flux.
BSB06 = {"Cl": 8.12, "Ga": 126.08, "8B": 5.69}
BSB06_TEX = ["& Cl(SNU)  & 8.12\n(6.58)", "& Ga  (SNU) &  126.08\n(118.88)", "$^8$B & 5.69 (4.51)"]
# Bahcall 2002, Table I: mean neutrino energy (MeV).
MEAN_TEX = {"pp": "0.2668&1.30987", "hep": "9.628&0.37370", "8B": "6.735&0.66305", "13N": "0.706&0.34577",
            "15O": "0.996&2.15706"}
GA_THRESHOLD = 0.2332  # MeV, Bahcall 1997 ("E_Threshold = 233.2 +- 0.5 keV")
CL_THRESHOLD = 0.814   # MeV, the threshold of 37Cl(nu, e)37Ar (not read from these sources)

# Where IPv6 does not work, urllib waits for its time-out before it tries IPv4. So try IPv4 first.
_getaddrinfo = socket.getaddrinfo
socket.getaddrinfo = lambda *a, **k: sorted(_getaddrinfo(*a, **k), key=lambda x: x[0] != socket.AF_INET)


def get(url: str, name: str) -> bytes:
    """Download url once into its own folder of the cache, RAW/name/."""
    folder = os.path.join(RAW, name)
    path = os.path.join(folder, os.path.basename(url))
    if not os.path.exists(path):
        os.makedirs(folder, exist_ok=True)
        for k in range(4):
            try:
                with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                    data = r.read()
                break
            except (urllib.error.URLError, TimeoutError):
                if k == 3:
                    raise
                time.sleep(5 * (k + 1))
        with open(path + ".part", "wb") as f:
            f.write(data)
        os.replace(path + ".part", path)
    with open(path, "rb") as f:
        return f.read()


def write(name, rows, header, comment):
    with open(os.path.join(EXTRACT, name), "w", newline="") as f:
        for c in comment:
            f.write(f"# {c}\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def latex_table(tex: str, label: str, ncol: int):
    """The numeric rows of the tabular after \\label{label}."""
    start = tex.index(f"\\label{{{label}}}")
    body = tex[start:tex.index("\\end{tabular}", start)]
    rows = []
    for line in body.splitlines():
        cells = line.strip().rstrip("\\").split("&")
        if len(cells) == ncol and re.fullmatch(r"\s*\d+\.\d+\s*", cells[0]):
            rows.append([float(c) for c in cells])
    return rows


def columns(rows, width):
    """Rows of side-by-side column groups, of width cells each, as one list sorted by energy."""
    return sorted(tuple(row[i:i + width]) for row in rows for i in range(0, len(row), width))


def integral(pts):
    return sum((b[0] - a[0]) * (a[1] + b[1]) / 2 for a, b in zip(pts, pts[1:]))


def mean(pts):
    return sum((b[0] - a[0]) * (a[0] * a[1] + b[0] * b[1]) / 2 for a, b in zip(pts, pts[1:])) / integral(pts)


def above(pts, e):
    """The part of the integral of a shape above energy e (linear between points)."""
    tot = 0.0
    for a, b in zip(pts, pts[1:]):
        if b[0] <= e:
            continue
        lo = max(a[0], e)
        plo = a[1] + (b[1] - a[1]) * (lo - a[0]) / (b[0] - a[0])
        tot += (b[0] - lo) * (plo + b[1]) / 2
    return tot


def main():
    os.makedirs(EXTRACT, exist_ok=True)
    tex, raw = {}, {}
    for name, (url, sha, member) in FILES.items():
        data = get(url, name)
        assert hashlib.sha256(data).hexdigest() == sha, f"{name}: the file is not the one checked on 2026-12-22"
        if url.startswith(ARXIV):
            if member:
                with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as tar:
                    tex[name] = tar.extractfile(member).read().decode("latin-1")
            else:
                tex[name] = gzip.decompress(data).decode("latin-1")
        else:
            raw[name] = data.decode("latin-1")

    # B16-GS98 fluxes (cm^-2 s^-1) and their 1-sigma model errors.
    rows = [line.split() for line in raw["fluxes"].splitlines() if line.strip() and line.split()[0][0].isdigit()]
    assert len(rows) == 8 and "Standard Solar Models - B16 arXiv:1611.09867" in raw["fluxes"]
    phi = {k: float(row[0]) * UNIT[k] for k, row in zip(KINDS, rows)}
    err = {k: float(row[1]) for k, row in zip(KINDS, rows)}

    # Continuum shapes from Bahcall 1997.
    b97 = tex["bahcall1997"]
    assert "Gallium solar neutrino experiments" in b97
    shape, dshape = {}, {}
    for k, label, step in (("pp", "ppnumerical", 5.0406), ("13N", "13Nnumerical", 14.264),
                           ("15O", "15Onumerical", 20.615), ("17F", "17Fnumerical", 20.671)):
        cap = b97[b97.rindex("\\caption", 0, b97.index(f"\\label{{{label}}}")):b97.index(f"\\label{{{label}}}")]
        assert f"in intervals of {step} keV" in cap and "normalized per MeV" in cap, (k, cap)
        pts = columns(latex_table(b97, label, 8), 2)
        steps = [b[0] - a[0] for a, b in zip(pts, pts[1:])]
        assert all(abs(s * 1000 - step) < 0.011 for s in steps) and abs(pts[0][0] * 1000 - step) < 0.011, k
        assert pts[-1][1] == 0 and all(p > 0 for _, p in pts[:-1]), k
        shape[k] = [(0.0, 0.0)] + pts
    # 8B from Winter et al. 2006: P normalized to 1000, so divided by 1000.
    w = tex["winter2006"]
    assert "The spectrum is normalized to 1000 when integrated in terms of MeV" in w
    trip = columns(latex_table(w, "tab:nutable", 15), 3)
    assert len(trip) == 155 and all(abs(b[0] - a[0] - 0.1) < 1e-6 for a, b in zip(trip, trip[1:]))
    shape["8B"] = [(0.0, 0.0)] + [(e, p / 1000) for e, p, _ in trip]
    dshape["8B"] = [0.0] + [d / 1000 for _, _, d in trip]
    # hep from PEANUTS: the 1000 rows up to the endpoint; the last row (20 MeV, 0) is past it and left out.
    text = raw["hep"]
    assert "Spectral shape of electron neutrinos produced by the HEP channel" in text and "56, 3391 (1997)" in text
    pts = [tuple(float(x) for x in line.split(",")) for line in text.splitlines() if line.strip()
           and not line.startswith("#")]
    assert len(pts) == 1001 and pts[-1] == (20.0, 0.0) and pts[-2][1] == 0.0
    shape["hep"] = [(0.0, 0.0)] + pts[:-1]

    # The PEANUTS copies of pp and 8B must give the same numbers.
    pp2 = [tuple(float(x) for x in line.split(",")) for line in raw["pp-peanuts"].splitlines()
           if line.strip() and not line.startswith("#")]
    assert pp2 == shape["pp"][1:], "pp"
    b2 = [tuple(float(x) for x in line.split(",")) for line in raw["8B-peanuts"].splitlines()
          if line.strip() and not line.startswith("#")]
    b2 = [t for t in b2 if t[0] <= 15.5 + 1e-9]
    assert len(b2) == len(trip) + 1 and b2[0] == (0.0, 0.0, 0.0), "8B"
    assert all(max(abs(x - y) for x, y in zip(u, v)) < 1e-9 for u, v in zip(b2[1:], trip)), "8B"
    print("the pp and 8B tables read from the papers are the same as the copies in PEANUTS")

    b02 = tex["bahcall2002"]
    for k in ("pp", "8B", "hep", "13N", "15O", "17F"):
        line = f"{k}: {len(shape[k]) - 1} points to {shape[k][-1][0]} MeV, integral {integral(shape[k]):.5f}, " \
               f"mean energy {mean(shape[k]):.4f} MeV"
        assert abs(integral(shape[k]) - 1) < 2e-3, line
        if k in MEAN_TEX:
            assert MEAN_TEX[k] in b02
            ref = float(MEAN_TEX[k].split("&")[0])
            line += f" (Bahcall 2002: {ref})"
            assert abs(mean(shape[k]) / ref - 1) < 0.01, line
        print(line)

    # The lines.
    for s in ("861.8\\,\\,{\\rm keV} +\n1.28\\,\\,{\\rm keV} = 863.1\\,\\,{\\rm keV},\\ \\ 89.7\\%",
              "384.3\\,\\,{\\rm keV} + 1.24\\,\\,{\\rm keV}\n= 385.5\\,\\,{\\rm keV},\\ \\ 10.3\\%",
              "known precisely and is $1.442232$ MeV", "q_{\\odot}~\\simeq~ 1.445 \\,\\, {\\rm MeV}",
              "$E_{\\rm Threshold} = 233.2 \\pm 0.5$ keV"):
        assert s in b97, s
    assert "89.7\\% 0.8631 MeV and 10.3\\% 0.3855 MeV" in b02
    # The other energies of Bahcall 2002 that ../ssm-profile uses.
    for s in ("1.445&1.19193", "0.814\\tablenotemark[1]&1.26008", "\\alpha\\left({\\rm ^{17}F}\\right) = 2.363~{\\rm MeV}"):
        assert s in b02, s
    lines = [("7Be", 0.8618, 0.8631, 0.897, phi["7Be"] * 0.897), ("7Be", 0.3843, 0.3855, 0.103, phi["7Be"] * 0.103),
             ("pep", 1.442232, 1.445, 1.0, phi["pep"])]

    # Gallium cross sections (Bahcall 1997), 1e-46 cm^2 (8B and hep 1e-42 cm^2), checked against BP00.
    row = "Best&11.72&204&7.14&71.7&2.40&60.4&113.7&113.9&70.0&58.1\\\\"
    assert row in b97
    sig = dict(zip(KINDS, (float(x) for x in row.rstrip("\\").split("&")[1:9])))
    sig = {k: v * (1e-42 if k in ("8B", "hep") else 1e-46) for k, v in sig.items()}
    b01 = tex["bahcall2001"]
    for s in BP00_TEX:
        assert s in b01, s
    check = {k: sig[k] * BP00[k][0] / 1e-36 for k in KINDS}
    assert all(abs(check[k] - BP00[k][2]) <= 0.06 + 0.03 * BP00[k][2] for k in KINDS), check
    print("gallium: sigma times the BP00 flux, against the BP00 rate (SNU): "
          + ", ".join(f"{k} {check[k]:.2f} / {BP00[k][2]}" for k in KINDS))
    ga = {k: sig[k] * phi[k] / 1e-36 for k in KINDS}
    cl = {k: BP00[k][1] * phi[k] / BP00[k][0] for k in KINDS}
    pred = {"Cl": (sum(cl.values()), math.sqrt(sum((cl[k] * err[k]) ** 2 for k in KINDS))),
            "Ga": (sum(ga.values()), math.sqrt(sum((ga[k] * err[k]) ** 2 for k in KINDS))),
            "8B": (phi["8B"] / 1e6, phi["8B"] / 1e6 * err["8B"]), "none": (0.0, 0.0)}
    print("B16-GS98 chlorine rate (SNU): " + ", ".join(f"{k} {cl[k]:.3f}" for k in KINDS)
          + f"; total {pred['Cl'][0]:.2f} +- {pred['Cl'][1]:.2f} (flux errors only)")
    print("B16-GS98 gallium rate (SNU): " + ", ".join(f"{k} {ga[k]:.2f}" for k in KINDS)
          + f"; total {pred['Ga'][0]:.1f} +- {pred['Ga'][1]:.1f} (flux errors only)")
    b06 = tex["bahcall2006"]
    for s in BSB06_TEX:
        assert s in b06, s

    # The experiments.
    with open(TYPED, newline="") as f:
        typed = list(csv.DictReader(line for line in f if not line.startswith("#")))
    out = []
    for t in typed:
        p, pe = pred[t["predicted_by"]]
        v = float(t["value"])
        ratio = f"{v / p:.3f}" if p else ""
        out.append([t[c] for c in ("experiment", "reaction", "quantity", "unit", "value", "stat_plus", "stat_minus",
                                   "syst_plus", "syst_minus", "period")]
                   + [f"{p:.4g}", f"{pe:.2g}", ratio, BSB06.get(t["predicted_by"], ""), t["ref"], t["doi"]])
        tot = math.sqrt(max(float(t["stat_plus"]), float(t["stat_minus"])) ** 2
                        + max(float(t["syst_plus"]), float(t["syst_minus"])) ** 2)
        print(f"{t['experiment']} {t['quantity']}: {v} +- {tot:.2f} {t['unit']}; B16-GS98 {p:.4g} +- {pe:.2g}"
              + (f"; measured / predicted = {v / p:.3f} +- {tot / p:.3f}" if p else ""))
    write("solar-neutrino-experiments.csv", out,
          ["experiment", "reaction", "quantity", "unit", "value", "stat_plus", "stat_minus", "syst_plus",
           "syst_minus", "period", "pred_b16_gs98", "pred_b16_gs98_unc", "ratio_meas_pred", "pred_bs05op_gs98",
           "ref", "doi"],
          ["Measured (typed from the papers, see CITATION.md) and predicted. 8B fluxes in 1e6 cm^-2 s^-1 as the "
           "experiments derive them assuming no flavour change; rates in SNU (1e-36 captures per atom per second)",
           "pred_b16_gs98: from the B16-GS98 fluxes; unc from the flux errors only. pred_bs05op_gs98: Bahcall, "
           "Serenelli and Basu 2006 (BS05(OP), GS98 abundances)"])

    # The spectrum and the lines.
    rows = []
    for k in ("pp", "13N", "15O", "17F", "hep", "8B"):
        keep = range(len(shape[k])) if k != "hep" else [i for i in range(len(shape[k])) if i % 10 == 0]
        for i in keep:
            e, p = shape[k][i]
            d = f"{dshape[k][i]:.6f}" if k in dshape else ""
            rows.append([k, f"{e:.5g}", f"{p:.6g}", d, f"{p * phi[k]:.5g}"])
    write("solar-neutrino-spectrum.csv", rows, ["source", "E_MeV", "P_per_MeV", "dP_per_MeV_1sigma",
                                                "flux_per_MeV_cm2_s"],
          ["Shapes: pp, 13N, 15O, 17F Bahcall 1997 (PRC 56, 3391); 8B Winter et al. 2006 (PRC 73, "
           "025503) divided by 1000; hep Bahcall's table (PEANUTS hep_shape.csv), every tenth row",
           "flux_per_MeV = B16-GS98 flux (Vinyoles et al. 2017) times P; the row E = 0, P = 0 of each source is added"])
    write("solar-neutrino-lines.csv",
          [[k, el, es, br, f"{f:.4g}"] for k, el, es, br, f in lines],
          ["source", "E_lab_MeV", "E_sun_MeV", "branch", "flux_cm2_s"],
          ["Lines: energies Bahcall 1997 (PRC 56, 3391) (in the Sun: shifted by the thermal "
           "energy); flux B16-GS98 (Vinyoles et al. 2017) times the branch"])

    # Numbers for the text.
    tot = sum(phi.values())
    print(f"all neutrinos at 1 au: {tot:.4g} cm^-2 s^-1; pp {100 * phi['pp'] / tot:.1f} percent, 7Be "
          f"{100 * phi['7Be'] / tot:.1f}, CNO {100 * (phi['13N'] + phi['15O'] + phi['17F']) / tot:.2f}, 8B "
          f"{100 * phi['8B'] / tot:.4f}")
    for e, what in ((GA_THRESHOLD, "gallium threshold"), (CL_THRESHOLD, "chlorine threshold"), (5.0, "5 MeV")):
        f = sum(phi[k] * above(shape[k], e) for k in shape) + sum(fl for _, _, es, _, fl in lines if es > e)
        print(f"flux above {e} MeV ({what}): {f:.4g} cm^-2 s^-1, {100 * f / tot:.3g} percent of all")
    print(f"8B above 5 MeV: {100 * above(shape['8B'], 5.0):.1f} percent; peak of the 8B spectrum at "
          f"{max(shape['8B'], key=lambda t: t[1])[0]} MeV; pp peak at {max(shape['pp'], key=lambda t: t[1])[0]} MeV, "
          f"endpoint {shape['pp'][-1][0]} MeV")

    sums = os.path.join(HERE, "SHA256SUMS")
    new = ""
    for p in sorted(os.listdir(EXTRACT)):
        with open(os.path.join(EXTRACT, p), "rb") as f:
            new += f"{hashlib.sha256(f.read()).hexdigest()}  extract/{p}\n"
    if os.path.exists(sums):
        with open(sums) as f:
            old = f.read()
        print("the extract is as before" if old == new else f"a checksum changed:\nnow\n{new}before\n{old}")
    else:
        with open(sums, "w") as f:
            f.write(new)


if __name__ == "__main__":
    main()
