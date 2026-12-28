# How to cite the data

Z. Rustamkulov, D. K. Sing, S. Mukherjee, E. May, J. Kirk, E. Schlawin, M. R. Line, C. Piaulet, A. Carter, N. E. Batalha and J. Goyal, "Products and Models for 'Early Release Science of the Exoplanet WASP-39b with JWST NIRSpec PRISM'", Zenodo, 2022, doi:10.5281/zenodo.7388032, <https://zenodo.org/records/7388032>. The record is under CC BY 4.0. Its one file, `W39_PRISM_data.zip` (284 909 288 bytes, SHA-256 a344ead58c4046ec74a224854d12fa98ab59774c37257a88498556f8974b8750), was fetched on 2026-12-24.

The paper: Z. Rustamkulov et al., "Early Release Science of the exoplanet WASP-39b with JWST NIRSpec PRISM", Nature 614, 659-663 (2023), doi:10.1038/s41586-022-05677-y (`refs/rustamkulov2023.yaml`). It says that the data behind its figures are in this record.

## The file of extract/

`wasp39b-firefly.csv` holds the member `transit_spectra/FIREFLy_transit_spec.h5` of the zip (SHA-256 02fa509fc8cd81eaa8451a378a72cb3df7488cfcf5ea83c3b74c978f978d884c): the transmission spectrum of the FIREFLy reduction, one of the four reductions of the paper, in 207 bins from 0.531 to 5.344 micrometres. The first line is a comment with the source. The columns are:

- `wavelength_um`: the middle of the bin, in micrometres.
- `depth`: the transit depth, $(R_\mathrm{p}/R_\star)^2$, as a share of the light (0.0225 is 2.25 percent).
- `depth_err`: its 1-sigma error, in the same unit.

The values are those of the file, written at 7 significant digits.

Used in A1, Chapter 13 (fig:exo-jwst, `figs/A1/a1-13-jwst.py`).
