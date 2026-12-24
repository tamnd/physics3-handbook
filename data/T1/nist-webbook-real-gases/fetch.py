"""Fetch the properties of real gases that T1 Chapter 13 uses from the NIST Chemistry WebBook.

Source: E. W. Lemmon, I. H. Bell, M. L. Huber and M. O. McLinden, "Thermophysical Properties of Fluid Systems", in
NIST Chemistry WebBook, NIST Standard Reference Database Number 69, https://webbook.nist.gov/chemistry/fluid/.
The WebBook computes each property from the reference equation of state of the fluid. Fetched on 2026-12-23:

  constants.csv       the critical temperature, pressure and density of 13 fluids, as the WebBook prints them, with the
                      molar mass (from the ratio of its densities in kg/m3 and mol/l) and Z_c = p_c/(rho_c R T_c),
                      the boiling point at one atmosphere (for carbon dioxide the WebBook prints the temperature at
                      which the solid has this vapour pressure) and the acentric factor.
  isotherms-300K.csv  the molar density at 300 K of helium, hydrogen, nitrogen, methane and carbon dioxide, from 0.5 MPa
                      to 60 MPa in steps of 0.5 MPa, and Z = p/(rho R T). Carbon dioxide is a liquid above 6.71 MPa.
  second-virial.csv   the second virial coefficient B(T) of the same five gases, in cm3/mol. It is worked out here and
                      does not stand in the WebBook: Z at 0.1, 0.2 and 0.3 MPa is taken as a parabola in p, and B is
                      R T times its slope at p = 0. A small difference between the R of the WebBook and ours drops
                      out of the slope.
  coexistence.csv     the pressure and the densities of liquid and vapour in equilibrium for ten fluids, from 0.56 T_c
                      (or just above the triple point) to 0.995 T_c.
  co2-andrews.csv     carbon dioxide at the six temperatures of Andrews's tables of 1869, from 1 MPa to 12 MPa.
  nitrogen-isobars.csv  nitrogen from 100 K to 700 K and from 0.1 MPa to 40 MPa: the enthalpy and the Joule-Thomson
                      coefficient.
  nitrogen-boiling.csv  liquid nitrogen and its vapour at one atmosphere: temperature, densities and enthalpies, on the
                      same zero of enthalpy as nitrogen-isobars.csv.
  hydrogen-tank.csv   the density of hydrogen at 288.15 K (15 °C) from 10 MPa to 90 MPa.
  jt-low-pressure.csv  the Joule-Thomson coefficient of helium, hydrogen, nitrogen and carbon dioxide at 0.1 MPa.

Run: python3 -I fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/nist-webbook-real-gases.
"""
import csv
import hashlib
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3",
                   "nist-webbook-real-gases")
R = 8.31446261815324
CAS = {"He": "C7440597", "H2": "C1333740", "Ne": "C7440019", "N2": "C7727379", "CO": "C630080", "O2": "C7782447",
       "Ar": "C7440371", "CH4": "C74828", "Kr": "C7439909", "Xe": "C7440633", "CO2": "C124389", "NH3": "C7664417",
       "H2O": "C7732185"}
GASES = ["He", "H2", "N2", "CH4", "CO2"]


def url(formula, action, kind, dunit="mol/l", **ranges):
    q = {"Action": action, "Wide": "on", "ID": CAS[formula], "Type": kind, "Digits": "8", "RefState": "DEF",
         "TUnit": "K", "PUnit": "MPa", "DUnit": dunit, "HUnit": "kJ/mol", "WUnit": "m/s", "VisUnit": "uPa*s",
         "STUnit": "N/m", **ranges}
    return "https://webbook.nist.gov/cgi/fluid.cgi?" + urllib.parse.urlencode(q)


def raw(name, address):
    path = os.path.join(RAW, name)
    if not os.path.exists(path):
        req = urllib.request.Request(address, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        for attempt in range(6):  # the WebBook sometimes answers 504 when it is busy
            try:
                with urllib.request.urlopen(req, timeout=300) as r:
                    body = r.read()
                break
            except urllib.error.HTTPError as err:
                if err.code < 500 or attempt == 5:
                    raise
                time.sleep(20)
        with open(path, "wb") as f:
            f.write(body)
        time.sleep(1)
    with open(path, encoding="utf-8", errors="replace") as f:
        return f.read()


def table(name, address):
    lines = raw(name + ".txt", address).splitlines()
    head = lines[0].split("\t")
    assert head[0] == "Temperature (K)", (name, head)
    return [dict(zip(head, ln.split("\t"))) for ln in lines[1:] if ln.strip()]


def isotherm(formula, t, low, high, inc):
    return table(f"{formula}-T{t}-{low}-{high}", url(formula, "Data", "IsoTherm", T=t, PLow=low, PHigh=high, PInc=inc))


def isobar(formula, p, low, high, inc):
    return table(f"{formula}-p{p}-{low}-{high}", url(formula, "Data", "IsoBar", P=p, TLow=low, THigh=high, TInc=inc))


def constants():
    out = {}
    for formula in CAS:
        text = re.sub(r"<[^>]*>", " ", raw(f"{formula}-page.html", url(
            formula, "Load", "IsoTherm", T="300", PLow="0.1", PHigh="0.2", PInc="0.1")))
        text = re.sub(r"\s+", " ", text)

        def grab(what, unit):
            return re.search(what + r" \([^)]*\) ([0-9.]+) " + unit, text).group(1)
        out[formula] = (grab("Critical temperature", "K"), grab("Critical pressure", "MPa"),
                        grab("Critical density", "mol/l"),
                        re.search(r"Normal boiling point ([0-9.]+) K", text).group(1),
                        re.search(r"Acentric factor (-?[0-9.]+)", text).group(1))
    return out


def write(name, comment, header, rows):
    out = os.path.join(HERE, "extract", name)
    with open(out, "w", newline="") as f:
        f.write("# " + comment + "\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    with open(out, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def second_virial(formula, low, high, inc):
    pts = [isobar(formula, p, low, high, inc) for p in ("0.1", "0.2", "0.3")]
    out = []
    for rows in zip(*pts):
        t = float(rows[0]["Temperature (K)"])
        z = [float(r["Pressure (MPa)"]) * 1000 / (float(r["Density (mol/l)"]) * R * t) for r in rows]
        if any(r["Phase"] == "liquid" for r in rows):
            continue
        slope = (-3 * z[0] + 4 * z[1] - z[2]) / 0.2 - (z[0] - 2 * z[1] + z[2]) / 0.01 * 0.1
        out.append((formula, f"{t:g}", f"{slope * R * t:.2f}"))
    return out


def boiling():
    rows = table("N2-boiling", url("N2", "Data", "SatT", PLow="0.1", PHigh="0.101325", PInc="0.001325"))
    return [(r["Temperature (K)"], r["Pressure (MPa)"], r["Density (l, mol/l)"], r["Density (v, mol/l)"],
             r["Enthalpy (l, kJ/mol)"], r["Enthalpy (v, kJ/mol)"]) for r in rows]


HEAD = "from the NIST Chemistry WebBook (SRD 69), by data/T1/nist-webbook-real-gases/fetch.py; "


def main():
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    crit = constants()
    const_rows = []
    for formula, (tc, pc, dc, tb, omega) in crit.items():
        a = table(f"{formula}-mass", url(formula, "Data", "IsoTherm", "kg/m3", T="300", PLow="1", PHigh="2", PInc="1"))
        b = table(f"{formula}-mole", url(formula, "Data", "IsoTherm", T="300", PLow="1", PHigh="2", PInc="1"))
        m = float(a[0]["Density (kg/m3)"]) / float(b[0]["Density (mol/l)"])
        zc = float(pc) * 1000 / (float(dc) * R * float(tc))
        const_rows.append((formula, tc, pc, dc, f"{m:.4f}", f"{zc:.4f}", tb, omega))
    iso_rows = []
    for g in GASES:
        rows = [r for r in isotherm(g, "300", "0.5", "60", "0.5")]
        for r in rows:
            p, d = float(r["Pressure (MPa)"]), float(r["Density (mol/l)"])
            iso_rows.append((g, f"{p:g}", f"{d:.5f}", f"{p * 1000 / (d * R * 300):.5f}", r["Phase"]))
    vir_rows = (second_virial("He", "10", "700", "5") + second_virial("H2", "40", "700", "10")
                + second_virial("N2", "100", "700", "10") + second_virial("CH4", "140", "600", "10")
                + second_virial("CO2", "240", "700", "10"))
    start = {"Ne": 0.57, "Ar": 0.565, "Kr": 0.565, "Xe": 0.565, "N2": 0.56, "O2": 0.56, "CO": 0.56, "CH4": 0.56,
             "CO2": 0.72, "H2O": 0.56}
    sat_rows = []
    for g, lo in start.items():
        tc = float(crit[g][0])
        rows = table(f"{g}-sat", url(g, "Data", "SatP", TLow=f"{lo * tc:.4f}", THigh=f"{0.9951 * tc:.4f}",
                                     TInc=f"{0.015 * tc:.5f}"))
        rows += table(f"{g}-sat-end", url(g, "Data", "SatP", TLow=f"{0.99 * tc:.4f}", THigh=f"{0.9951 * tc:.4f}",
                                          TInc=f"{0.005 * tc:.5f}"))
        sat_rows += [(g, r["Temperature (K)"], r["Pressure (MPa)"], r["Density (l, mol/l)"], r["Density (v, mol/l)"])
                     for r in rows]
    tank_rows = [(r["Pressure (MPa)"], r["Density (mol/l)"]) for r in isotherm("H2", "288.15", "10", "90", "10")]
    and_rows = []
    for t in ("13.1", "21.5", "31.1", "32.5", "35.5", "48.1"):
        for r in isotherm("CO2", f"{float(t) + 273.15:.2f}", "1", "12", "0.1"):
            and_rows.append((t, r["Pressure (MPa)"], r["Density (mol/l)"], r["Phase"]))
    n2_rows = []
    for p in ["0.1"] + [f"{x}" for x in range(2, 42, 2)]:
        for r in isobar("N2", p, "100", "700", "10"):
            n2_rows.append((p, r["Temperature (K)"], r["Enthalpy (kJ/mol)"], r["Joule-Thomson (K/MPa)"], r["Phase"]))
    jt_rows = []
    for g, lo, hi, inc in (("He", "10", "700", "5"), ("H2", "40", "700", "10"), ("N2", "100", "700", "10"),
                           ("CO2", "240", "700", "10")):
        jt_rows += [(g, r["Temperature (K)"], r["Joule-Thomson (K/MPa)"]) for r in isobar(g, "0.1", lo, hi, inc)]
    # checks against numbers of the literature
    vir = {(g, t): float(b) for g, t, b in vir_rows}
    assert abs(vir["N2", "300"] + 4.5) < 0.5 and abs(vir["CO2", "300"] + 122) < 2, (vir["N2", "300"], vir["CO2", "300"])
    assert abs(vir["He", "300"] - 11.8) < 0.3 and abs(vir["CH4", "300"] + 42) < 1, (vir["He", "300"], vir["CH4", "300"])
    head = HEAD
    sums = {
        "constants.csv": write("constants.csv", "critical constants " + head + "T in K, p in MPa, rho in mol/L, M in"
                               " g/mol", ["formula", "Tc_K", "pc_MPa", "rhoc_mol_L", "M_g_mol", "Zc", "Tb_K",
                                          "omega"], const_rows),
        "isotherms-300K.csv": write("isotherms-300K.csv", "five gases at 300 K " + head + "p in MPa, rho in mol/L",
                                    ["formula", "p_MPa", "rho_mol_L", "Z", "phase"], iso_rows),
        "second-virial.csv": write("second-virial.csv", "second virial coefficient worked out from densities " + head
                                   + "T in K, B in cm3/mol", ["formula", "T_K", "B_cm3_mol"], vir_rows),
        "coexistence.csv": write("coexistence.csv", "liquid and vapour in equilibrium " + head + "T in K, p in MPa,"
                                 " rho in mol/L", ["formula", "T_K", "p_MPa", "rho_l", "rho_v"], sat_rows),
        "co2-andrews.csv": write("co2-andrews.csv", "carbon dioxide at the temperatures of Andrews " + head
                                 + "t in deg C, p in MPa, rho in mol/L", ["t_C", "p_MPa", "rho_mol_L", "phase"],
                                 and_rows),
        "nitrogen-isobars.csv": write("nitrogen-isobars.csv", "nitrogen " + head + "p in MPa, T in K, H in kJ/mol,"
                                      " mu_JT in K/MPa", ["p_MPa", "T_K", "H_kJ_mol", "mu_K_MPa", "phase"], n2_rows),
        "nitrogen-boiling.csv": write("nitrogen-boiling.csv", "liquid nitrogen and its vapour in equilibrium " + head
                                      + "T in K, p in MPa, rho in mol/L, H in kJ/mol",
                                      ["T_K", "p_MPa", "rho_l", "rho_v", "H_l", "H_v"], boiling()),
        "hydrogen-tank.csv": write("hydrogen-tank.csv", "hydrogen at 288.15 K " + head + "p in MPa, rho in mol/L",
                                   ["p_MPa", "rho_mol_L"], tank_rows),
        "jt-low-pressure.csv": write("jt-low-pressure.csv", "Joule-Thomson coefficient at 0.1 MPa " + head
                                     + "T in K, mu in K/MPa", ["formula", "T_K", "mu_K_MPa"], jt_rows),
    }
    path = os.path.join(HERE, "SHA256SUMS")
    old = {}
    if os.path.exists(path):
        with open(path) as f:
            old = dict(reversed(ln.split()) for ln in f if ln.strip())
    for name, digest in sums.items():
        key = "extract/" + name
        print(key, "new" if key not in old else "as before" if old[key] == digest else "CHANGED; check the WebBook")
    if not old:
        with open(path, "w") as f:
            f.writelines(f"{d}  extract/{n}\n" for n, d in sums.items())
    print({n: len(r) for n, r in (("constants", const_rows), ("300 K", iso_rows), ("B", vir_rows), ("sat", sat_rows),
                                  ("Andrews", and_rows), ("N2", n2_rows), ("JT", jt_rows))})


if __name__ == "__main__":
    main()
