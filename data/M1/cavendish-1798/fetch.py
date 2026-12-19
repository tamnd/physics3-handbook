"""Write the extract of the 29 densities of the Earth that Cavendish measured in 1798, and check it.

Source: H. Cavendish, "Experiments to determine the density of the Earth", Philosophical Transactions of the Royal
Society of London 88, 469-526 (1798), doi:10.1098/rstl.1798.0022. Cavendish gave his results in a table at the end
of the paper. S. M. Stigler, "Do robust estimators work with real data?", The Annals of Statistics 5 (6), 1055-1098
(1977), doi:10.1214/aos/1176343997, printed the 29 values in a table of his study of estimators.

The paper gives its results as a printed table, not as a data file, so there is nothing to download as data. The 29
values below were typed in the order of the measurements. Each is the mean density of the Earth relative to water.
After the sixth value Cavendish changed the wire of the balance for a stiffer one. In the 1798 paper the third value,
4.88, was taken as 5.88 in the mean, which is why the paper gives 5.48.

Run: python fetch.py           writes extract/densities.csv and extract/conditions.json, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and the table, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILES = ("densities.csv", "conditions.json")

# density of the Earth relative to water, in the order of the measurements (Cavendish 1798; Stigler 1977)
DENSITY = [5.50, 5.61, 4.88, 5.07, 5.26, 5.55, 5.36, 5.29, 5.58, 5.65, 5.57, 5.53, 5.62, 5.29, 5.44, 5.34, 5.79, 5.10,
           5.27, 5.39, 5.42, 5.47, 5.63, 5.34, 5.46, 5.30, 5.75, 5.68, 5.85]
FIRST_WIRE = 6   # the first six values were measured with the first wire

CONDITIONS = {
    "source": "Cavendish 1798, Phil. Trans. R. Soc. Lond. 88, 469-526, doi:10.1098/rstl.1798.0022; "
              "values as printed by Stigler 1977, Ann. Statist. 5, 1055-1098, doi:10.1214/aos/1176343997",
    "quantity": "mean density of the Earth relative to water",
    "apparatus": "torsion balance; the wire was changed for a stiffer one after the sixth measurement",
    "note": "the 1798 paper took the third value, 4.88, as 5.88 in its mean of 5.48",
    "columns": {"n": "number of the measurement, in order", "density": "density relative to water",
                "first_wire": "1 for the first six measurements, made with the first wire, else 0"},
    "rows": len(DENSITY),
}


def table() -> str:
    lines = ["n,density,first_wire"]
    lines += [f"{i + 1},{d:.2f},{1 if i < FIRST_WIRE else 0}" for i, d in enumerate(DENSITY)]
    return "\n".join(lines) + "\n"


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def checks():
    assert len(DENSITY) == 29
    mean = sum(DENSITY) / len(DENSITY)
    assert abs(mean - 5.448) < 0.0005, mean
    slip = DENSITY[:2] + [5.88] + DENSITY[3:]
    assert abs(sum(slip) / len(slip) - 5.48) < 0.005, "the mean of the paper"
    assert min(DENSITY) == DENSITY[2] == 4.88 and max(DENSITY) == 5.85


if __name__ == "__main__":
    checks()
    if "--check" in sys.argv:
        want = dict(reversed(line.split()) for line in open(os.path.join(HERE, "SHA256SUMS")) if line.strip())
        bad = [f for f in FILES if sha(os.path.join(OUT, f)) != want.get(f"extract/{f}")]
        assert open(os.path.join(OUT, "densities.csv")).read() == table(), "the extract differs from the table"
        print("ok" if not bad else f"changed: {', '.join(bad)}")
        sys.exit(1 if bad else 0)
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "densities.csv"), "w").write(table())
    json.dump(CONDITIONS, open(os.path.join(OUT, "conditions.json"), "w"), indent=1)
    open(os.path.join(OUT, "conditions.json"), "a").write("\n")
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        for nm in FILES:
            f.write(f"{sha(os.path.join(OUT, nm))}  extract/{nm}\n")
    print(f"{len(DENSITY)} values, mean {sum(DENSITY) / len(DENSITY):.3f}")
