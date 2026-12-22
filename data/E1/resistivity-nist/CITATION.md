# Citation

R. A. Matula, "Electrical resistivity of copper, gold, palladium, and silver", *Journal of Physical and Chemical Reference Data* **8**, 1147-1298 (1979). doi:[10.1063/1.555614](https://doi.org/10.1063/1.555614).

P. D. Desai, T. K. Chu, H. M. James and C. Y. Ho, "Electrical resistivity of selected elements", *Journal of Physical and Chemical Reference Data* **13**, 1069-1096 (1984). doi:[10.1063/1.555723](https://doi.org/10.1063/1.555723).

P. D. Desai, H. M. James and C. Y. Ho, "Electrical resistivity of aluminum and manganese", *Journal of Physical and Chemical Reference Data* **13**, 1131-1172 (1984). doi:[10.1063/1.555725](https://doi.org/10.1063/1.555725).

The book references are `matula1979`, `desai1984a` and `desai1984b` in `refs/`.

- `extract/copper.csv` is Table 2 of Matula 1979 (page 1161), the total resistivity of annealed copper of purity 99.999 percent from 1 K to the melting point.
- `extract/tungsten.csv` is Table 5 of Desai et al. 1984 (page 1094), tungsten from 100 K to 3600 K.
- `extract/aluminium.csv` is Table 1 of Desai, James and Ho 1984 (page 1134), aluminium from 100 K to 900 K.

All values are corrected for thermal expansion. The column `u_percent` gives the uncertainty that each review states in its text for the range of temperature.

Transcribed by hand from the NIST reprints for Physics 3.0, volume E1, chapter 6, and checked by `fetch.py`.
