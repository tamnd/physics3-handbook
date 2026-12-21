# How to cite the data

NOAA Global Monitoring Laboratory, Solar Calculator. https://gml.noaa.gov/grad/solcalc/. The formulas of the file https://gml.noaa.gov/grad/solcalc/main.js (SHA-256 in SHA256SUMS), read on 21 December 2026 and run for Hanoi, Sydney and Helsinki on 20 March, 21 June, 23 September and 22 December 2027.

The page says that its formulas come from Jean Meeus, Astronomical Algorithms (Willmann-Bell, 1991; second edition 1998). It says that its sunrise and sunset are accurate to within a minute for places between latitudes 72 degrees south and 72 degrees north. NOAA no longer maintains the calculator, so the extract is a record of the formulas as they were read.

The extract keeps the times in minutes to 0.001 minute, more digits than the page shows, so that a program can be compared with the formulas and not with the rounding of the page. The function calcSolNoon of main.js takes the equation of time at the time jd - 0.5 + offset, half a day before the noon, so its noon can differ by up to 14 s from the noon that its own equation of time at the noon gives. The column `eqtime_min` is the equation of time at the noon of the column `noon_min`.

In the book: `refs/gml2026.yaml`.
