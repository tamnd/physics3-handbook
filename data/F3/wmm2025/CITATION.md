# Citation

A. Chulliat, W. Brown, M. Nair, N. Gomez Perez, L.-Y. Young, C. Watson, N. Boneh, C. Beggan, B. Meyer and M. Paniccia, *The US/UK World Magnetic Model for 2025-2030: Technical Report* (NOAA National Centers for Environmental Information, 2025). doi:[10.25923/prbc-s316](https://doi.org/10.25923/prbc-s316).

The model values: NOAA NCEI Geomagnetic Modeling Team and British Geological Survey, *World Magnetic Model 2025* (2024). doi:[10.25921/aqfd-sd83](https://doi.org/10.25921/aqfd-sd83). The coefficient file `WMM2025.COF` (header `2025.0 WMM-2025 11/13/2024`) comes in the zip at https://www.ncei.noaa.gov/sites/default/files/2024-12/WMM2025COF.zip, linked from https://www.ncei.noaa.gov/products/world-magnetic-model, accessed 21 December 2026.

The book reference is `chulliat2025` in `refs/chulliat2025.yaml`.

- `extract/wmm2025-coefficients.csv` holds the 90 coefficients of the file as published.
- `extract/br-sphere.csv` and `extract/flux.csv` are computed by `fetch.py` from the coefficients at 2025.0. They are not measurements: they are the main field of the model, without the fields of the crust and of the currents above the Earth, which change the field at a place by up to a few hundred nanotesla.

Computed for Physics 3.0, volume F3, chapter 8, and checked by `fetch.py`: the field that it computes agrees with the 100 test values of NCEI in the zip to 0.001 nT. The outward flux through the sphere r = 6371.2 km is 7.8555e9 Wb on the grids of 2, 1 and 0.5 degrees, and the net flux falls by a factor of 4 each time the grid step halves (from -4.1e5 Wb at 5 degrees to -4.2e3 Wb at 0.5 degrees), as the error of the midpoint rule does; the net flux of the model is zero.
