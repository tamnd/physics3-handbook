"""The CO2 data of the F3 Chapter 10 figures and the straight line of least squares through it.

This is a file of its own because phb takes a name such as "R1" in a program that also has the name of the data folder
as the folder data/R1. The circuits of _f3_10.py have a resistor with that name.
"""

import csv
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
CO2_CSV = os.path.join(HERE, "..", "..", "data", "F3", "mauna-loa-co2", "extract", "co2-annual.csv")


def co2(first: int = 1959, last: int = 2025):
    """The yearly means of data/F3/mauna-loa-co2 (umol/mol) from first to last: years, means, uncertainties."""
    ys, cs, us = [], [], []
    with open(CO2_CSV, newline="") as f:
        for row in csv.DictReader(f):
            y = int(row["year"])
            if first <= y <= last:
                ys.append(y)
                cs.append(float(row["co2_umol_mol"]))
                us.append(float(row["unc_umol_mol"]))
    return np.array(ys), np.array(cs), np.array(us)


def line_fit(x, y):
    """The straight line of least squares a + b x, from the 2 by 2 normal equations."""
    N = np.array([[len(x), x.sum()], [x.sum(), (x * x).sum()]])
    return np.linalg.solve(N, np.array([y.sum(), (x * y).sum()]))
