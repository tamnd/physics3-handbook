"""Fetch the heat capacities of helium, nitrogen, carbon dioxide and liquid water, and the boiling line of isobutane,
from the NIST Chemistry WebBook.

Source: E. W. Lemmon, I. H. Bell, M. L. Huber and M. O. McLinden, "Thermophysical Properties of Fluid Systems", in
NIST Chemistry WebBook, NIST Standard Reference Database Number 69, https://webbook.nist.gov/chemistry/fluid/.
The WebBook computes each property from the reference equation of state of the fluid. Fetched on 2026-12-22:

  gases.csv  isobars of helium (C7440597), nitrogen (C7727379) and carbon dioxide (C124389) at 0.101325 MPa
             (one standard atmosphere), from 250 K to 1000 K in steps of 50 K; C_V and C_p in J/(mol K).
  water.csv  an isobar of liquid water (C7732185) at 0.101325 MPa, from 273.16 K (the WebBook starts at the triple point) to 368.16 K in steps of 5 K;
             C_V and C_p in J/(kg K).

Fetched on 2026-12-23:

  isobutane.csv  the saturated liquid and vapour of isobutane (C75285, the refrigerant R600a) from 203.15 K to
                 403.15 K in steps of 5 K (the critical point is at 407.81 K): the pressure in MPa, and the specific
                 enthalpy in kJ/kg, the specific entropy in kJ/(kg K) and the density in kg/m3 of each phase. The
                 enthalpy and the entropy count from the reference state of the WebBook (200 kJ/kg and 1 kJ/(kg K)
                 for the liquid at 273.15 K).

Fetched on 2026-12-23 for T1 Chapter 11, with eight digits, so that the figures can take differences of them:

  water-isobars.csv  liquid water at 0.101325 MPa and at 0.201325 MPa, from 274.15 K to 372.15 K in steps of 1 K:
                     the density at both pressures in kg/m3, and at 0.101325 MPa the specific heat capacities c_V
                     and c_p in J/(kg K) and the speed of sound in m/s.
  water-298K.csv     liquid water at 298.15 K from 0.1 MPa to 10.1 MPa in steps of 0.5 MPa: the density in kg/m3
                     and the specific entropy in J/(kg K), counted from the reference state of the WebBook.

Fetched on 2026-12-23 for T1 Chapter 12:

  water-saturation.csv  water on the line of saturation, from 274.15 K to 646.15 K in steps of 1 K (the triple point
                        is at 273.16 K and the critical point at 647.096 K): the pressure in MPa, and the density in
                        kg/m3, the specific enthalpy in kJ/kg, the specific entropy in kJ/(kg K) and the specific heat
                        capacity c_p in kJ/(kg K) of the liquid and of the vapour. The enthalpy and the entropy count
                        from the reference state of IAPWS-95 (zero for the liquid at the triple point).
  co2-saturation.csv    carbon dioxide (C124389) on the line of saturation, from 217 K to 304 K in steps of 1 K (the
                        triple point is at 216.59 K and the critical point at 304.13 K), with the same columns. The
                        enthalpy and the entropy count from the reference state of the WebBook.

The extracts of 2026-12-22 keep the values as the WebBook gives them, to five significant digits (the heat capacities of water are
the WebBook's J/(g K) times 1000; an entropy in J/(g K) is the same number in kJ/(kg K)).

Run: python3 -I fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/nist-webbook-fluids.
"""
import csv
import hashlib
import os
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "nist-webbook-fluids")
GASES = [("He", "helium", "C7440597"), ("N2", "nitrogen", "C7727379"), ("CO2", "carbon dioxide", "C124389")]


def query(cas: str, low: str, high: str, inc: str, hunit: str, dunit: str) -> str:
    q = {"Action": "Data", "Wide": "on", "ID": cas, "Type": "IsoBar", "Digits": "5", "P": "0.101325",
         "THigh": high, "TLow": low, "TInc": inc, "RefState": "DEF", "TUnit": "K", "PUnit": "MPa",
         "DUnit": dunit, "HUnit": hunit, "WUnit": "m/s", "VisUnit": "uPa*s", "STUnit": "N/m"}
    return "https://webbook.nist.gov/cgi/fluid.cgi?" + urllib.parse.urlencode(q)


def precise(cas: str, kind: str, fixed: str, low: str, high: str, inc: str) -> str:
    q = {"Action": "Data", "Wide": "on", "ID": cas, "Type": kind, "Digits": "8", "THigh": high, "TLow": low,
         "TInc": inc, "PHigh": high, "PLow": low, "PInc": inc, "RefState": "DEF", "TUnit": "K", "PUnit": "MPa",
         "DUnit": "kg/m3", "HUnit": "kJ/kg", "WUnit": "m/s", "VisUnit": "uPa*s", "STUnit": "N/m"}
    q["P" if kind == "IsoBar" else "T"] = fixed
    for k in (("PHigh", "PLow", "PInc") if kind == "IsoBar" else ("THigh", "TLow", "TInc")):
        del q[k]
    return "https://webbook.nist.gov/cgi/fluid.cgi?" + urllib.parse.urlencode(q)


def saturation(cas: str, low: str, high: str, inc: str) -> str:
    q = {"Action": "Data", "Wide": "on", "ID": cas, "Type": "SatP", "Digits": "5", "THigh": high, "TLow": low,
         "TInc": inc, "RefState": "DEF", "TUnit": "K", "PUnit": "MPa", "DUnit": "kg/m3", "HUnit": "kJ/kg",
         "WUnit": "m/s", "VisUnit": "uPa*s", "STUnit": "N/m"}
    return "https://webbook.nist.gov/cgi/fluid.cgi?" + urllib.parse.urlencode(q)


def fetch(name: str, url: str) -> list[dict]:
    path = os.path.join(RAW, name + ".txt")
    if not os.path.exists(path):
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    lines = open(path, encoding="utf-8").read().splitlines()
    head = lines[0].split("\t")
    assert head[0] == "Temperature (K)", head
    return [dict(zip(head, ln.split("\t"))) for ln in lines[1:] if ln.strip()]


def write(name: str, comment: str, header: list[str], rows: list) -> str:
    out = os.path.join(HERE, "extract", name)
    with open(out, "w", newline="") as f:
        f.write("# " + comment + "\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    return hashlib.sha256(open(out, "rb").read()).hexdigest()


def main():
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    gas_rows = []
    for formula, _, cas in GASES:
        rows = fetch(formula, query(cas, "250", "1000", "50", "kJ/mol", "mol/l"))
        assert len(rows) == 16 and all(r["Phase"] == "vapor" for r in rows), (formula, len(rows))
        gas_rows += [(formula, r["Temperature (K)"], r["Cv (J/mol*K)"], r["Cp (J/mol*K)"]) for r in rows]
    water = fetch("H2O", query("C7732185", "273.15", "368.15", "5", "kJ/kg", "kg/m3"))
    assert len(water) == 20 and all(r["Phase"] == "liquid" for r in water), len(water)
    water_rows = [(r["Temperature (K)"], f"{float(r['Cv (J/g*K)']) * 1000:.1f}", f"{float(r['Cp (J/g*K)']) * 1000:.1f}")
                  for r in water]
    sat = fetch("C4H10", saturation("C75285", "203.15", "403.15", "5"))
    assert len(sat) == 41, len(sat)
    keys = ["Temperature (K)", "Pressure (MPa)", "Enthalpy (l, kJ/kg)", "Entropy (l, J/g*K)", "Density (l, kg/m3)",
            "Enthalpy (v, kJ/kg)", "Entropy (v, J/g*K)", "Density (v, kg/m3)"]
    sat_rows = [tuple(r[k] for k in keys) for r in sat]
    # checks against the values that the book prints
    cold = [r for r in sat_rows if r[0] == "248.15"][0]
    warm = [r for r in sat_rows if r[0] == "313.15"][0]
    assert cold[1:4] == ("0.058427", "144.43", "0.78738") and cold[5:7] == ("520.99", "2.3048"), cold
    assert warm[1:4] == ("0.53121", "296.28", "1.3263") and warm[5:7] == ("607.80", "2.3211"), warm
    lo = fetch("H2O-isobar-0.101325", precise("C7732185", "IsoBar", "0.101325", "274.15", "372.15", "1"))
    hi = fetch("H2O-isobar-0.201325", precise("C7732185", "IsoBar", "0.201325", "274.15", "372.15", "1"))
    assert len(lo) == len(hi) == 99 and all(r["Phase"] == "liquid" for r in lo + hi), (len(lo), len(hi))
    assert all(a["Temperature (K)"] == b["Temperature (K)"] for a, b in zip(lo, hi))
    isobar_rows = [(a["Temperature (K)"], a["Density (kg/m3)"], b["Density (kg/m3)"],
                    f"{float(a['Cv (J/g*K)']) * 1000:.5f}", f"{float(a['Cp (J/g*K)']) * 1000:.5f}",
                    a["Sound Spd. (m/s)"]) for a, b in zip(lo, hi)]
    iso = fetch("H2O-isotherm-298.15", precise("C7732185", "IsoTherm", "298.15", "0.1", "10.1", "0.5"))
    assert len(iso) == 21 and all(r["Phase"] == "liquid" for r in iso), len(iso)
    iso_rows = [(r["Pressure (MPa)"], r["Density (kg/m3)"], f"{float(r['Entropy (J/g*K)']) * 1000:.5f}")
                for r in iso]
    sat_keys = ["Temperature (K)", "Pressure (MPa)", "Density (l, kg/m3)", "Density (v, kg/m3)", "Enthalpy (l, kJ/kg)",
                "Enthalpy (v, kJ/kg)", "Entropy (l, J/g*K)", "Entropy (v, J/g*K)", "Cp (l, J/g*K)", "Cp (v, J/g*K)"]
    wsat = fetch("H2O-saturation", saturation("C7732185", "274.15", "646.15", "1"))
    csat = fetch("CO2-saturation", saturation("C124389", "217", "304", "1"))
    assert len(wsat) == 373 and len(csat) == 88, (len(wsat), len(csat))
    wsat_rows = [tuple(r[k] for k in sat_keys) for r in wsat]
    csat_rows = [tuple(r[k] for k in sat_keys) for r in csat]
    # the density maximum of water lies between 277 K and 278 K
    dens = [float(r[1]) for r in isobar_rows]
    assert max(range(len(dens)), key=dens.__getitem__) in (2, 3), dens[:6]
    he300 = [r for r in gas_rows if r[0] == "He" and r[1] == "300.00"][0]
    n2300 = [r for r in gas_rows if r[0] == "N2" and r[1] == "300.00"][0]
    assert he300[2:] == ("12.473", "20.786") and n2300[2:] == ("20.819", "29.172"), (he300, n2300)
    sums = {
        "extract/gases.csv": write(
            "gases.csv", "He, N2 and CO2 at 0.101325 MPa from the NIST Chemistry WebBook (SRD 69), by"
            " data/T1/nist-webbook-fluids/fetch.py; T in K, C_V and C_p in J/(mol K)",
            ["formula", "T_K", "Cv_J_molK", "Cp_J_molK"], gas_rows),
        "extract/water.csv": write(
            "water.csv", "liquid water at 0.101325 MPa from the NIST Chemistry WebBook (SRD 69; IAPWS-95), by"
            " data/T1/nist-webbook-fluids/fetch.py; T in K, c_V and c_p in J/(kg K)",
            ["T_K", "cv_J_kgK", "cp_J_kgK"], water_rows),
        "extract/isobutane.csv": write(
            "isobutane.csv", "saturated isobutane (R600a) from the NIST Chemistry WebBook (SRD 69), by"
            " data/T1/nist-webbook-fluids/fetch.py; T in K, p in MPa, h in kJ/kg, s in kJ/(kg K), rho in kg/m3,"
            " l the liquid and v the vapour",
            ["T_K", "p_MPa", "h_l", "s_l", "rho_l", "h_v", "s_v", "rho_v"], sat_rows),
        "extract/water-isobars.csv": write(
            "water-isobars.csv", "liquid water at 0.101325 MPa and 0.201325 MPa from the NIST Chemistry WebBook"
            " (SRD 69; IAPWS-95), eight digits, by data/T1/nist-webbook-fluids/fetch.py; T in K, rho in kg/m3 at"
            " each pressure, and at 0.101325 MPa c_V and c_p in J/(kg K) and the speed of sound w in m/s",
            ["T_K", "rho_kgm3", "rho_hi_kgm3", "cv_J_kgK", "cp_J_kgK", "w_m_s"], isobar_rows),
        "extract/water-298K.csv": write(
            "water-298K.csv", "liquid water at 298.15 K from the NIST Chemistry WebBook (SRD 69; IAPWS-95), eight"
            " digits, by data/T1/nist-webbook-fluids/fetch.py; p in MPa, rho in kg/m3, s in J/(kg K) from the"
            " reference state of the WebBook",
            ["p_MPa", "rho_kgm3", "s_J_kgK"], iso_rows),
        "extract/water-saturation.csv": write(
            "water-saturation.csv", "water on the line of saturation from the NIST Chemistry WebBook (SRD 69;"
            " IAPWS-95), by data/T1/nist-webbook-fluids/fetch.py; T in K, p in MPa, rho in kg/m3, h in kJ/kg, s and"
            " c_p in kJ/(kg K), l the liquid and v the vapour",
            ["T_K", "p_MPa", "rho_l", "rho_v", "h_l", "h_v", "s_l", "s_v", "cp_l", "cp_v"], wsat_rows),
        "extract/co2-saturation.csv": write(
            "co2-saturation.csv", "carbon dioxide on the line of saturation from the NIST Chemistry WebBook (SRD 69;"
            " Span and Wagner 1996), by data/T1/nist-webbook-fluids/fetch.py; T in K, p in MPa, rho in kg/m3, h in"
            " kJ/kg, s and c_p in kJ/(kg K), l the liquid and v the vapour",
            ["T_K", "p_MPa", "rho_l", "rho_v", "h_l", "h_v", "s_l", "s_v", "cp_l", "cp_v"], csat_rows),
    }
    path = os.path.join(HERE, "SHA256SUMS")
    old = dict(reversed(ln.split()) for ln in open(path) if ln.strip()) if os.path.exists(path) else {}
    for name, digest in sums.items():
        if name in old:
            print(name, "is as before" if old[name] == digest else
                  f"changed: SHA-256 {digest}, before {old[name]}; check the WebBook")
    new = {n: d for n, d in sums.items() if n not in old}
    if new:
        with open(path, "a") as f:
            f.writelines(f"{d}  {n}\n" for n, d in new.items())
    print(f"{len(gas_rows)} rows of gases, {len(water_rows)} rows of water, {len(sat_rows)} rows of isobutane, "
          f"{len(isobar_rows)} rows of the water isobars, {len(iso_rows)} of the isotherm, {len(wsat_rows)} of"
          f" saturated water and {len(csat_rows)} of saturated carbon dioxide")


if __name__ == "__main__":
    main()
