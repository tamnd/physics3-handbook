# How to cite the data

G. M. Clemence, "The Relativity Effect in Planetary Motions", Reviews of Modern Physics 19, 361-364 (1947). doi:10.1103/RevModPhys.19.361.

Bertrand Berche and Ernesto Medina, "The advance of Mercury's perihelion", arXiv:2402.04643 (2024). doi:10.48550/arXiv.2402.04643.

Anna M. Nobili and Clifford M. Will, "The real value of Mercury's perihelion advance", Nature 320, 39-41 (1986). doi:10.1038/320039a0.

The extract holds the parts of the turn of Mercury's perihelion that Clemence gave in 1947: the pull of each planet, the asphericity of the Sun, the general precession of the equinoxes, their sum, the observed advance and the remaining difference, all in arcseconds a century, with the uncertainties of Clemence. It also holds the general relativity effect, as Clemence gave it and as Nobili and Will corrected it. The values were typed from Table 2 of Berche and Medina, which quotes Clemence; `fetch.py` holds them and writes the extract.

## Columns

- `part`: the cause of the part, or the name of a total.
- `kind`: `planet`, `sun`, `frame` (the turn of the axes of the coordinates), `total`, `observed`, `difference` or `theory`.
- `arcsec_per_century`: the value, in arcseconds in a Julian century.
- `uncertainty`: the uncertainty that the table gives, in the same unit; empty if the table gives none.
- `source`: where the value comes from.

## A doubt about the sum

The nine parts add to 5557.154, but the table prints the sum as 5557.18, 0.026 more. The abstract of Berche and Medina gives 531.54 for the planets; the planets of the table add to 531.499 (531.509 with the Sun). The difference is much smaller than the uncertainty 0.85 of the sum, and it does not change the remaining difference 42.56 within its uncertainty 0.94. `derived.json` records both sums. The book uses the printed parts and says which sum it uses.

In the book: `refs/clemence1947.yaml`, `refs/berche2024.yaml` and `refs/nobili1986.yaml`.
