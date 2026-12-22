"""Fetch the B16-GS98 standard solar model of Vinyoles et al. (2017) for A1 Chapter 7: the structure of the Sun from
the centre to the surface, the neutrino fluxes and where in the core each kind of neutrino is made.

Sources, fetched on 2026-12-22:
1. The model files of Vinyoles et al. 2017 (ApJ 835, 202; arXiv:1611.09867) were put online by A. Serenelli at
   http://www.ice.cat/personal/aldos/Solar_Data.html (later http://www.ice.csic.es/personal/aldos/Solar_Data.html).
   On the day of the fetch ice.cat did not resolve and ice.csic.es answered 404 for the page and for every file; the
   Wayback Machine refused the host of the fetch (HTTP 429). The script therefore reads copies kept in two public
   code repositories, each fixed to one commit:
   - the structure and composition of the GS98 model, as data/solar_models/SolarModel_B16-GS98.dat of
     SolarAxionFlux (S. Hoof and L. Thormaehlen, https://github.com/sebhoof/SolarAxionFlux, commit bea5b9c):
     https://raw.githubusercontent.com/sebhoof/SolarAxionFlux/bea5b9c199fc907fa016b0aedc04b2cbabf99978/data/solar_models/SolarModel_B16-GS98.dat
   - where the neutrinos are made, and the neutrino fluxes, as Data/nudistr_b16_gs98.dat and Data/fluxes_b16.dat
     of PEANUTS (M. Lucente, T. Gonzalo and others, https://github.com/michelelucente/PEANUTS, commit d41ee99):
     https://raw.githubusercontent.com/michelelucente/PEANUTS/d41ee993105f8873d65302533ec810df7edbc53f/Data/nudistr_b16_gs98.dat
     https://raw.githubusercontent.com/michelelucente/PEANUTS/d41ee993105f8873d65302533ec810df7edbc53f/Data/fluxes_b16.dat
   The copies come from two groups; the script checks them against each other and against the paper.
2. The LaTeX source of the paper, version 4, to check the numbers of its Tables 4 and 6:
   https://arxiv.org/e-print/1611.09867v4

What the script does (standard library only):
- Checks the SHA-256 of the three model files (fixed commits) and of the paper, the headers and units (T in K, rho in g/cm^3,
  P in dyn/cm^2; mass, radius and luminosity in solar units), the 2000 rows from r = 0.0005 to 1 R_sun, and that
  the copies agree with each other (the temperature at the same radius) and with Table 4 of the paper (surface
  helium Y_S, central Y_C and Z_C).
- Checks the fluxes of fluxes_b16.dat against Table 6 of the paper and says where they differ.
- Checks that m(R) = integral of 4 pi r^2 rho dr and P(a) - P(b) = integral of G m rho / r^2 dr hold, with
  R_sun = 6.9598e10 cm and M_sun = 1.989e33 g (the values of the Bahcall and GARSTEC models; the files are in solar
  units and do not give them).
- Writes extract/ssm-b16-gs98-profile.csv: the innermost row and every fifth row (r = 0.0025, 0.0050, ... 1 R_sun)
  in SI units, with the hydrogen and helium-4 mass fractions, L(r)/L_sun as given, and the luminosity of the pp
  chain and of the CNO cycle inside r, estimated from where the neutrinos are made (below).
- Writes extract/ssm-b16-gs98-neutrino-fluxes.csv: the flux at 1 au of each kind of neutrino with its 1-sigma
  model error, the mean neutrino energy and the energy left in the Sun per neutrino (Bahcall 2002, Table I), and
  the radii inside which 10, 50 and 90 percent of that kind are made.
- Writes extract/ssm-b16-gs98-neutrino-production.csv: for r = 0.001 to 0.5 R_sun in steps of 0.001, the
  fraction of each kind of neutrino made per unit r/R_sun (each column integrates to 1), as given.
- The pp and CNO luminosities: each neutrino stands for a known energy alpha_i left in the Sun (Bahcall 2002,
  PRC 65, 025801, Table I: pp 13.0987, pep 11.9193, hep 3.7370, 7Be 12.6008, 8B 6.6305, 13N 3.4577,
  15O 21.5706, 17F 2.363 MeV). So L_pp(r) = 4 pi (1 au)^2 times the sum over the pp-chain kinds of
  alpha_i Phi_i F_i(r), with F_i the fraction of kind i made inside r, and the same for the CNO kinds. Away from
  the centre the pp chain is not in equilibrium (helium-3 builds up), so the split at a given r is an estimate;
  the totals hold to the small terms the luminosity constraint leaves out.
- Prints the central values, the radii inside which 50, 90 and 99 percent of the luminosity is made, the base of
  the convection zone, the mean density, the share of the CNO cycle and the checks.

Run: python fetch.py  (the cache is $XDG_CACHE_HOME/physics3/ssm-profile)
"""
import csv
import hashlib
import io
import math
import os
import socket
import tarfile
import time
import urllib.error
import urllib.request

SAF = "https://raw.githubusercontent.com/sebhoof/SolarAxionFlux/bea5b9c199fc907fa016b0aedc04b2cbabf99978/data/solar_models/"
PEANUTS = "https://raw.githubusercontent.com/michelelucente/PEANUTS/d41ee993105f8873d65302533ec810df7edbc53f/Data/"
FILES = {  # name: (url, sha256)
    "struct": (SAF + "SolarModel_B16-GS98.dat", "ac9a1bdfd72699bd3d702d90b95ad853618b563475e072c9748a9e7e375f3f33"),
    "nudistr": (PEANUTS + "nudistr_b16_gs98.dat", "3c5c6afb19fd8c2455c462bfeac757959c3b3c7d03575b411648eda57acf2378"),
    "fluxes": (PEANUTS + "fluxes_b16.dat", "20ce71e5f5a84876f26a727e64eefc4789bd7400cbca88b58bb798f5939703f2"),
}
PAPER = "https://arxiv.org/e-print/1611.09867v4"
PAPER_SHA = "3597e0c3a4091bb8619f54afa1651258d76d7625ee1dff899c0e95572ea258b4"
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "ssm-profile")
EXTRACT = os.path.join(HERE, "extract")
UA = {"User-Agent": "physics3-handbook-data/1.0"}

R_SUN = 6.9598e10      # cm
M_SUN = 1.989e33       # g
L_SUN = 3.8418e33      # erg/s, the luminosity of the B16 calibration (Table 3 of the paper)
AU = 1.495978707e13    # cm
MEV = 1.602176634e-6   # erg
G = 6.674e-8           # cgs
KINDS = ["pp", "pep", "hep", "7Be", "8B", "13N", "15O", "17F"]
UNIT = {"pp": 1e10, "pep": 1e8, "hep": 1e3, "7Be": 1e9, "8B": 1e6, "13N": 1e8, "15O": 1e8, "17F": 1e6}
# Bahcall 2002, PRC 65, 025801, Table I: mean neutrino energy in the Sun and energy alpha left in the Sun per
# neutrino (MeV); 17F: alpha from Bahcall 2002 (equation labelled alphaf17), mean energy 0.998 of the 17F spectrum of Bahcall 1997.
E_NU = {"pp": 0.2668, "pep": 1.445, "hep": 9.628, "7Be": 0.814, "8B": 6.735, "13N": 0.706, "15O": 0.996, "17F": 0.998}
ALPHA = {"pp": 13.0987, "pep": 11.9193, "hep": 3.7370, "7Be": 12.6008, "8B": 6.6305, "13N": 3.4577,
         "15O": 21.5706, "17F": 2.363}
CNO = ("13N", "15O", "17F")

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


def table(text: str):
    return [[float(x) for x in line.split()] for line in text.splitlines() if line.strip() and not line.startswith("#")]


def interp_x(xs, ys, y):
    """The x at which the rising sequence ys first reaches y (linear interpolation)."""
    for i in range(1, len(ys)):
        if ys[i] >= y:
            return xs[i - 1] + (xs[i] - xs[i - 1]) * (y - ys[i - 1]) / (ys[i] - ys[i - 1])
    return float("nan")


def write(name, rows, header, comment):
    with open(os.path.join(EXTRACT, name), "w", newline="") as f:
        for c in comment:
            f.write(f"# {c}\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def main():
    os.makedirs(EXTRACT, exist_ok=True)
    raw = {}
    for name, (url, sha) in FILES.items():
        raw[name] = get(url, name)
        assert hashlib.sha256(raw[name]).hexdigest() == sha, f"{name}: the file is not the one checked on 2026-12-22"
    data = get(PAPER, "paper")
    assert hashlib.sha256(data).hexdigest() == PAPER_SHA, "paper: the file is not the one checked on 2026-12-22"
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as tar:
        tex = tar.extractfile("vinyoles16.tex").read().decode("latin-1")
    assert "A new Generation of Standard Solar Models" in tex

    # The structure.
    text = raw["struct"].decode("latin-1")
    for s in ("# B16: A new Generation of Standard Solar Models", "Structure and detailed composition of the GS98 "
              "model", "Mass, radius and luminosity are normalized", "T, rho, P in cgs", "Abundances in mass fraction"):
        assert s in text, s
    head = [line for line in text.splitlines() if line.startswith("#  Mass")][0].split()[1:]
    assert head[:9] == ["Mass", "Radius", "Temp", "Rho", "Pres", "Lumi", "H1", "He4", "He3"], head
    s = table(text)
    assert len(s) == 2000 and all(len(row) == len(head) for row in s)
    m, r, T, rho, P, L, X, Y = ([row[k] for row in s] for k in range(8))
    he3 = [row[8] for row in s]
    assert abs(r[0] - 0.0005) < 1e-9 and r[-1] == 1.0 and all(b > a for a, b in zip(r, r[1:]))
    assert all(b >= a for a, b in zip(m, m[1:])) and m[-1] == 1.0
    # Table 4 of the paper, B16-GS98: Y_S 0.2426, R_CZ 0.7116, Y_C 0.6328, Z_C 0.0200.
    for t in ("$\\ysur$& $0.2426 \\pm 0.0059 $", "$\\rcz/\\rsun$& $0.7116 \\pm 0.0048$",
              "$\\ycen$& $0.6328 \\pm 0.0053 $", "$\\zcen$& $0.0200 \\pm 0.0014 $"):
        assert t in tex, t
    zc = 1 - X[0] - Y[0] - he3[0]
    assert abs(Y[-1] - 0.2426) < 5e-5 and abs(Y[0] - 0.6328) < 5e-4 and abs(zc - 0.0200) < 5e-4, (Y[-1], Y[0], zc)

    # Where the neutrinos are made; must agree with the structure.
    text = raw["nudistr"].decode("latin-1")
    for t in ("Distribution of neutrino fluxes in the B16(GS98) standard solar model", "# 1) Radius of the zone in "
              "units of one solar radius", "# 2) Temperature in units of 10^6 deg (K)",
              "# 5) Fraction of pp neutrinos", "# 12) Fraction of florine 17 neutrinos"):
        assert t in text, t
    nd = table(text)
    assert len(nd) == 1000 and all(len(row) == 12 for row in nd) and abs(nd[-1][0] - 0.5) < 1e-9
    worst = 0.0
    for i, row in enumerate(nd):
        assert abs(row[0] - r[i]) < 1e-9
        worst = max(worst, abs(row[1] * 1e6 - T[i]) / T[i])
    print(f"temperature of the two copies at the same radius: largest difference {100 * worst:.3f} percent")
    assert worst < 1e-3, worst
    dr = 0.0005
    cum, total = {}, {}
    for j, k in enumerate(KINDS):
        tot, c = 0.0, []
        for row in nd:
            tot += row[4 + j] * dr
            c.append(tot)
        assert abs(tot - 1) < 1e-3, (k, tot)
        total[k] = tot
        cum[k] = [x / tot for x in c]
    print("sum of the production fractions times dr: " + ", ".join(f"{k} {total[k]:.5f}" for k in KINDS))

    # The fluxes, checked against Table 6 of the paper.
    rows = [line.split() for line in raw["fluxes"].decode("latin-1").splitlines()
            if line.strip() and line.split()[0][0].isdigit()]
    assert len(rows) == 8, rows
    flux = {k: float(row[0]) for k, row in zip(KINDS, rows)}
    ferr = {k: float(row[1]) for k, row in zip(KINDS, rows)}
    paper = {"pp": "$5.98(1 \\pm 0.006)$", "pep": "$ 1.44(1 \\pm 0.01) $", "hep": "$7.98(1 \\pm 0.30) $",
             "7Be": "$ 4.93(1 \\pm 0.06)$", "8B": "$5.46(1 \\pm 0.12)$", "13N": "$2.78(1 \\pm 0.15)$",
             "15O": "$2.05(1 \\pm 0.17)$", "17F": "$5.29(1 \\pm 0.20)$"}
    for k, v in paper.items():
        assert v in tex, k
        pv, pe = v.strip("$ ").split("(1 \\pm")
        pe = pe.strip(" )")
        if abs(float(pv) - flux[k]) > 1e-9 or abs(float(pe) - ferr[k]) > 1e-9:
            print(f"note: {k} flux {flux[k]} (1 +- {ferr[k]}) in fluxes_b16.dat but {pv} (1 +- {pe}) in Table 6 of "
                  "the paper; the file is kept")
    phi = {k: flux[k] * UNIT[k] for k in KINDS}

    # Mass and hydrostatic checks, cgs.
    rc = [x * R_SUN for x in r]
    mass, x0, d0 = 0.0, 0.0, rho[0]
    for x, d in zip(rc, rho):
        mass += 2 * math.pi * (x0 * x0 * d0 + x * x * d) * (x - x0)
        x0, d0 = x, d
    # Hydrostatic balance in integral form, P(a) - P(b) = integral from a to b of G m rho / r^2 dr: P has four
    # digits, too few for a derivative from neighbouring rows, but enough for the drop over a span.
    g = [G * m[i] * M_SUN * rho[i] / rc[i] ** 2 for i in range(len(r))]
    hyd = []
    for a, b in ((0.0005, 0.1), (0.1, 0.25), (0.25, 0.5), (0.5, 0.7), (0.7, 0.9), (0.9, 0.99)):
        i0, i1 = round(a / 0.0005) - 1, round(b / 0.0005) - 1
        hyd.append((P[i0] - P[i1]) / sum((g[i] + g[i + 1]) / 2 * (rc[i + 1] - rc[i]) for i in range(i0, i1)))
    assert abs(mass / M_SUN - 1) < 1e-3 and all(abs(h - 1) < 2e-3 for h in hyd), (mass / M_SUN, hyd)
    mean = M_SUN / (4 / 3 * math.pi * R_SUN ** 3)
    print(f"mass integral of 4 pi r^2 rho dr = {mass / M_SUN:.4f} M_sun; pressure drop / integral of G m rho / r^2 "
          f"over r = 0-0.1, 0.1-0.25, 0.25-0.5, 0.5-0.7, 0.7-0.9, 0.9-0.99 R_sun: "
          + ", ".join(f"{h:.4f}" for h in hyd))
    print(f"mean density 3 M / (4 pi R^3) = {mean * 1000:.1f} kg/m^3, {mean / rho[0]:.5f} of the central density")

    # Luminosity of the pp chain and of the CNO cycle inside r, from the neutrinos.
    norm = L_SUN / (4 * math.pi * AU ** 2) / MEV  # MeV cm^-2 s^-1
    lpp, lcno = [0.0] * len(r), [0.0] * len(r)
    for i in range(len(r)):
        for k in KINDS:
            term = ALPHA[k] * phi[k] * (cum[k][i] if i < len(nd) else 1.0) / norm
            if k in CNO:
                lcno[i] += term
            else:
                lpp[i] += term
    print(f"luminosity constraint: sum of alpha_i Phi_i = {lpp[-1] + lcno[-1]:.4f} L_sun; pp chain {lpp[-1]:.4f}, "
          f"CNO cycle {lcno[-1]:.5f} L_sun ({100 * lcno[-1] / (lpp[-1] + lcno[-1]):.2f} percent)")
    imax = max(range(len(r)), key=lambda i: abs(lpp[i] + lcno[i] - L[i]))
    print(f"L_pp + L_CNO - L(r): largest difference {lpp[imax] + lcno[imax] - L[imax]:+.4f} L_sun at r = {r[imax]}")

    keep = [0] + [i for i in range(len(r)) if i % 5 == 4]
    write("ssm-b16-gs98-profile.csv",
          [(f"{r[i]:.4f}", f"{m[i]:.7f}", f"{T[i]:.4g}", f"{rho[i] * 1000:.4g}", f"{P[i] / 10:.4g}", f"{L[i]:.5f}",
            f"{X[i]:.5f}", f"{Y[i]:.5f}", f"{lpp[i]:.5f}", f"{lcno[i]:.6f}") for i in keep],
          ["r_R", "m_M", "T_K", "rho_kg_m3", "P_Pa", "L_Lsun", "X_H1", "Y_He4", "Lpp_Lsun_est", "Lcno_Lsun_est"],
          ["B16-GS98 standard solar model (Vinyoles et al. 2017, ApJ 835, 202): the innermost row and every fifth "
           "row of the structure file; rho from g/cm^3 times 1000, P from dyn/cm^2 times 0.1",
           "R_sun = 6.9598e8 m, M_sun = 1.989e30 kg, L_sun = 3.8418e26 W; L_Lsun as given (0.99891 at the surface); "
           "Lpp and Lcno estimated from where the neutrinos are made (see CITATION.md)"])
    rad = {k: [interp_x([0.0] + r[:len(nd)], [0.0] + cum[k], q) for q in (0.1, 0.5, 0.9)] for k in KINDS}
    write("ssm-b16-gs98-neutrino-fluxes.csv",
          [(k, f"{phi[k]:.3e}", f"{ferr[k]:g}", E_NU[k], ALPHA[k], *(f"{x:.3f}" for x in rad[k])) for k in KINDS],
          ["source", "flux_cm2_s", "frac_unc_1sigma", "mean_E_nu_MeV", "alpha_MeV", "r10_R", "r50_R", "r90_R"],
          ["B16-GS98 neutrino fluxes at 1 au (fluxes_b16.dat; Table 6 of Vinyoles et al. 2017 has 5.29e6 for 17F), "
           "mean neutrino energy and energy left in the Sun per neutrino (Bahcall 2002, PRC 65, 025801, Table I)",
           "r10, r50, r90: radius inside which 10, 50, 90 percent of the neutrinos of the kind are made"])
    write("ssm-b16-gs98-neutrino-production.csv",
          [(f"{row[0]:.4f}", *(f"{v:.5g}" for v in row[4:])) for row in nd[1::2]],
          ["r_R"] + [f"dF_{k}_dr" for k in KINDS],
          ["B16-GS98: fraction of each kind of neutrino made per unit r/R_sun (nudistr_b16_gs98.dat, every second "
           "row); each column integrates to 1 over 0 < r < 0.5 R_sun"])

    # The numbers for the chapter.
    print(f"innermost row r = {r[0]} R_sun: T = {T[0]:.4g} K, rho = {rho[0] * 1000:.4g} kg/m^3, "
          f"P = {P[0] / 10:.4g} Pa, X = {X[0]:.4f}, Y = {Y[0]:.4f}, Z = {zc:.4f}")
    print(f"surface row: T = {T[-1]:.4g} K, X = {X[-1]:.4f}, Y = {Y[-1]:.4f}, L = {L[-1]} L_sun as given")
    for q in (0.5, 0.9, 0.99):
        print(f"{100 * q:.0f} percent of the luminosity is made inside r = {interp_x(r, L, q * L[-1]):.4f} R_sun, "
              f"m = {interp_x(m, L, q * L[-1]):.4f} M_sun")
    icz = min(i for i in range(len(r)) if all(abs(X[j] - X[-1]) < 1e-5 for j in range(i, len(r))))
    nab = [(math.log(T[i + 1]) - math.log(T[i - 1])) / (math.log(P[i + 1]) - math.log(P[i - 1]))
           for i in (icz - 20, icz + 20)]
    print(f"base of the convection zone (X the same as at the surface to 1e-5 outside it): r = {r[icz]:.4f} R_sun, "
          f"m = {m[icz]:.4f} M_sun, T = {T[icz]:.4g} K, rho = {rho[icz] * 1000:.4g} kg/m^3 (paper: R_CZ = "
          f"0.7116 +- 0.0048); dlnT/dlnP = {nab[0]:.3f} at r = {r[icz - 20]:.3f}, {nab[1]:.3f} at r = {r[icz + 20]:.3f}")
    for q in (0.1, 0.25, 0.5):
        i = min(range(len(r)), key=lambda i: abs(r[i] - q))
        print(f"r = {r[i]}: T = {T[i]:.4g} K, rho = {rho[i] * 1000:.4g} kg/m^3, P = {P[i] / 10:.4g} Pa, "
              f"m = {m[i]:.4f}, L = {L[i]:.4f}, X = {X[i]:.4f}")
    print(f"half of the mass lies inside r = {interp_x(r, m, 0.5):.4f} R_sun")
    for k in KINDS:
        print(f"{k}: {phi[k]:.3e} cm^-2 s^-1 (1 +- {ferr[k]}); 10, 50, 90 percent made inside r = "
              f"{rad[k][0]:.3f}, {rad[k][1]:.3f}, {rad[k][2]:.3f} R_sun")
    tot = sum(phi.values())
    print(f"all neutrinos at 1 au: {tot:.3e} cm^-2 s^-1; from the Sun {tot * 4 * math.pi * AU ** 2:.3e} per second")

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
