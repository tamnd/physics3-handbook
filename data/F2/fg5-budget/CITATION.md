# How to cite the data

E. Rodríguez Pujol, "Absolute Gravity Network in Spain", Física de la Tierra 17, 147-163 (2005). https://revistas.ucm.es/index.php/FITE/article/view/FITE0505110147A.

The extract is Table 2 of the paper, "FG5 budget estimate (Niebauer 1995)": fifteen sources of error of the FG5 absolute gravimeter, each with its standard uncertainty in microgal, and the total of 1.1 microGal. The table reproduces the budget of T. M. Niebauer, G. S. Sasagawa, J. E. Faller, R. Hilt and F. Klopping, "A new generation of absolute gravimeters", Metrologia 32, 159-180 (1995), doi:10.1088/0026-1394/32/3/004. That paper is not open access, and the extract was not compared with it. The values were typed from the open table; `fetch.py` holds them and writes the extract.

The uncertainty. Each term is a standard uncertainty in microGal (1 microGal = 1e-8 m/s^2 = 10 nm/s^2), to one decimal. The root sum of squares of the fifteen terms is 1.105 microGal, which rounds to the printed total of 1.1. The table covers the instrument only: it gives no corrections, no Type A or Type B, and no terms for tides, ocean loading, air pressure, polar motion or the vertical gravity gradient. The few numbers from the text of the paper that `conditions.json` keeps (the speed-of-light correction of about -11 microGal, the admittance of air pressure) are marked as such.

In the book: `refs/rodriguezpujol2005gravity.yaml`. F2 uses the data in Chapter 5 (the budget of the FG5 beside the budget of the phone pendulum).
