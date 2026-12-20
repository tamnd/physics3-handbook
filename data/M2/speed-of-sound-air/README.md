# The speed of sound in air, from the formula of Cramer (1993)

The file `extract/speed.csv` gives the speed of sound in air at the pressure 101325 Pa and 420 parts per million of carbon dioxide, for each whole degree from 0 to 30 degrees Celsius, in dry air and at the relative humidity 50 and 100 percent. The values are computed by `fetch.py` from the formula of Cramer (1993); they are not a measurement. The docstring of `fetch.py` gives the formula, its coefficients and the moist-air formulas that turn the relative humidity into the mole fraction of water vapour.

The columns are `t_C` (the temperature in degrees Celsius), and `c_dry`, `c_rh50` and `c_rh100` (the speed in m/s at the relative humidity 0, 50 and 100 percent, rounded to 0.01 m/s).

M2 Chapter 8 compares the speed of sound from the tube of `lab:stw-string-tube` with this table at the temperature of the room.

Run `python3 -I fetch.py` (standard library only) to compute the table and compare it with `extract/speed.csv` and `SHA256SUMS`; add `--write` to write them again.
