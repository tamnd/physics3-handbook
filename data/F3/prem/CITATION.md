# How to cite the data

Adam M. Dziewonski and Don L. Anderson, "Preliminary reference Earth model", Physics of the Earth and Planetary Interiors 25 (4), 297-356 (1981). doi:10.1016/0031-9201(81)90046-7.

The extract is the density part of Table 1 of the paper: for each region of the Earth between two radii, the four coefficients of the density as a cubic polynomial in x = r/a, with a = 6371 km. The bounds and the coefficients were typed from the table; `fetch.py` holds them and writes the extract. The file `prem-profile.csv` is computed from them: the density every 10 km, both values at each radius where the density jumps, and the mass inside each radius, from exact integration of the polynomials.

The model gives the mass of the Earth as 5.973e24 kg and the moment of inertia factor I/(M a^2) as 0.3308. `fetch.py` checks both.

In the book: `refs/dziewonski1981.yaml`.
