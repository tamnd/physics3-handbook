# How to cite the data

The data collect measured and recommended values of the speed of light from 1849 to 1983. Each value is cited to the source it was typed from. The main sources are these.

- H. Fizeau, Comptes rendus 29 (1849), pp. 90-92, and L. Foucault, Comptes rendus 55 (1862), pp. 501-503.
- S. Newcomb, Astronomical Papers Vol. II, Part III (1891), p. 202. A. A. Michelson, Astronomical Papers Vol. I, p. 141, and Vol. II, pp. 243-244.
- R. T. Birge, Reports on Progress in Physics 8 (1941), pp. 90-134, Table 1. It was read as reprinted by Bokulich and Bocchi, Figure 2.
- C. I. Aslakson, "The Velocity of Light", International Hydrographic Review 41 (1) (1964), Tables I to X.
- NBS Technical News Bulletin 47 (10) (1963), pp. 175-177, for the NAS-NRC value of 1963.
- J. W. M. DuMond and E. R. Cohen, Rev. Mod. Phys. 25 (1953), p. 706. E. R. Cohen and others, Rev. Mod. Phys. 27 (1955), pp. 377 and 379.
- E. R. Cohen and B. N. Taylor, J. Phys. Chem. Ref. Data 2 (1973), pp. 663-734.
- Resolution 1 of the 17th CGPM (1983), as given by the BIPM.

All were read on 2026-12-23. Cite the source of each value, as the `source` and `location` columns give it.

`measurements.csv` holds one row for each measured value as one source prints it. The same experiment can appear in several sources. The columns are:

- `id`: a short name for the row.
- `year`: the year of the measurement. For Birge's rows it is his epoch, such as 1879.5.
- `epoch_printed`: the epoch or year as printed, where it is not a plain year.
- `authors`, `method`: as printed. Distances, frequencies and Birge's method codes are kept in `method`.
- `value_printed`, `unit_printed`, `uncertainty_printed`: the value, its unit and its uncertainty as printed.
- `value_km_s`, `uncertainty_km_s`: the same in km/s. Fizeau's value is converted here, as the note says.
- `uncertainty_kind`: what the source says the uncertainty is. "not stated" means the source does not say.
- `source`: the key of the file in `refs/`. `location`: the table, page or equation.
- `main_series`: 1 for one row per experiment, the row to plot. 0 for the same experiment in another source.
- `note`: what else the source says about the value.
- `original_published_km_s`, `birge_weight_printed`: two more columns of Birge's Table 1.
- `z`: (value_km_s - 299792.458) / uncertainty_km_s. `misses_c` is 1 when the stated interval does not hold 299792.458 km/s.

`recommended.csv` holds the adopted values, from Birge 1929 to the definition of 1983. Its columns are the same, with `body` for the authors.

`conditions.json` gives z for every row, and the count of intervals that miss c. The counts are given for all rows, for the main series, by source and by kind of uncertainty. It recomputes Birge's weighted means and Aslakson's group means. It also lists what was not found.

The uncertainty. The sources state their uncertainties in different kinds. Birge's Table 1 gives probable errors. Michelson's 51 km/s and Essen's errors are limiting errors. Foucault's 500 km/s is a bound on the corrections. DuMond and Cohen give standard errors in 1953 and 1955. The NAS-NRC limits of 1963 are three standard errors. Cohen and Taylor give one standard deviation. Aslakson's tables do not say what their errors are. So `z` uses each uncertainty as printed. `z_standard` in `conditions.json` turns probable errors into standard deviations with the factor 1.48 of Henrion and Fischhoff. It also divides the NAS-NRC limits by 3. Other kinds are not converted.

In the main series, 36 of the 40 values state an uncertainty, and 15 of these intervals miss c. Of the 16 values with a standard uncertainty, 7 miss c by more than one standard deviation. Of the 11 recommended values with an uncertainty, 4 miss c: Birge 1934, Birge 1941, Dorsey 1944 and Cohen and others 1955. The value of 1955 was not adjusted. It is Froome's result of 1954, held fixed. The main series has two Essen rows for 1950. Aslakson cites them to two different papers.

In the book: `refs/fizeau1849.yaml`, `refs/foucault1862.yaml`, `refs/newcomb1891.yaml`, `refs/michelson1880.yaml`, `refs/michelson1891.yaml`, `refs/birge1929.yaml`, `refs/birge1941.yaml`, `refs/bokulich2022.yaml`, `refs/aslakson1964.yaml`, `refs/dumond1953.yaml`, `refs/cohen1955.yaml`, `refs/nbs1963.yaml`, `refs/cohen1973.yaml`, `refs/henrion1986.yaml`, `refs/cgpm1983.yaml`. F2 uses the data in Chapter 12, section 04, for the plot of c against year with error bars.
