# Citation

C. D. Beggan, C. Kloss, P. Amblard and others, "International Geomagnetic Reference Field: the fourteenth generation", *Earth, Planets and Space* **78**, 127 (2026). doi:[10.1186/s40623-025-02360-0](https://doi.org/10.1186/s40623-025-02360-0).

The coefficients of IGRF-14 are published by the International Association of Geomagnetism and Aeronomy (IAGA), Division V, Working Group V-MOD, and distributed by the NOAA National Centers for Environmental Information at https://www.ngdc.noaa.gov/IAGA/vmod/coeffs/igrf14coeffs.txt, accessed 20 December 2026.

The book reference is `beggan2026` in `refs/beggan2026.yaml`.

- `extract/sites.csv` is the field of the model at the ground at 14 cities on 1 January 2026, computed by `fetch.py` from the coefficients. It is not a measurement: it is the main field of the model, without the fields of the crust and of the currents above the Earth, which change the field at a place by up to a few hundred nanotesla, and more near magnetic rocks.

Computed for Physics 3.0, volume E1, chapter 7, and checked by `fetch.py`. The values agree with the program `ppigrf` 2.2.0, which has the IGRF-14 coefficients, to 0.005 microtesla and 0.005 degree.
