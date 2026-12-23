# How to cite the data

## The distances

R. B. Tully, C. Kourkchi, H. M. Courtois et al., "Cosmicflows-4", The Astrophysical Journal 944, 94 (2023), doi:10.3847/1538-4357/ac94d8. The table is in VizieR as J/ApJ/944/94 (doi:10.26093/cds/vizier.19440094), read from the mirror at <https://vizier.cfa.harvard.edu/>. The distance modulus of each galaxy is the one from type Ia supernovae (column DMsnIa), with its uncertainty (e_DMsnIa). The supernova scale of Cosmicflows-4 is tied to its own zero point, from Cepheids and the tip of the red giant branch, so the Hubble constant that these distances give depends on that zero point.

The names come from HyperLEDA, VizieR catalogue VII/237 (G. Paturel et al., "HYPERLEDA. I. Identification and designation of galaxies", Astronomy and Astrophysics 412, 45-55 (2003)). A galaxy with no name there is called by its PGC number.

## The spectra and redshifts

The spectra and redshifts come from the legacy survey of the Sloan Digital Sky Survey (SDSS-I and SDSS-II), as Data Release 18 serves them (<https://skyserver.sdss.org/dr18/> and <https://dr18.sdss.org/sas/dr18/>). The survey is described by D. G. York et al., "The Sloan Digital Sky Survey: Technical Summary", The Astronomical Journal 120, 1579-1587 (2000), doi:10.1086/301513, and the release by A. Almeida et al., "The Eighteenth Data Release of the Sloan Digital Sky Surveys: Targeting and First Spectra from SDSS-V", The Astrophysical Journal Supplement Series 267, 44 (2023), doi:10.3847/1538-4365/acda98. The redshift `z_sdss` is heliocentric. The wavelengths of the spectra are in vacuum.

SDSS asks that non-commercial publications that use its data include this acknowledgement (<https://classic.sdss.org/collaboration/credits.php>, read on 2026-12-23):

> Funding for the SDSS and SDSS-II has been provided by the Alfred P. Sloan Foundation, the Participating Institutions, the National Science Foundation, the U.S. Department of Energy, the National Aeronautics and Space Administration, the Japanese Monbukagakusho, the Max Planck Society, and the Higher Education Funding Council for England. The SDSS Web Site is http://www.sdss.org/.

## The choice of galaxies

`fetch.py` runs the queries on 2026-12-23. It matches the galaxies of Cosmicflows-4 with a supernova distance to the SDSS spectra within 1 arcsec, keeps the star-forming spectra (so that H-alpha is bright) with a distance uncertainty of at most 0.15 mag, and keeps one galaxy in each bin of 20 Mpc from 40 to 260 Mpc: the one with the smallest uncertainty. This gave 11 galaxies out of 66 candidates. The rule is fixed in advance, so the sample is not chosen by how well it fits a line.

## Columns

`galaxies.csv`:

- `pgc`, `name`: the PGC number and the first name in HyperLEDA (empty if none).
- `ra`, `dec`: the position of the SDSS spectrum in degrees (J2000).
- `plate`, `mjd`, `fiber`: the SDSS spectrum.
- `z_sdss`, `zerr_sdss`: the heliocentric redshift of SDSS and its uncertainty.
- `subclass`: the SDSS class of the spectrum (STARFORMING or STARBURST).
- `vcmb_cf4`: the velocity in the frame of the cosmic microwave background in Cosmicflows-4, in km/s.
- `dm_snia`, `e_dm_snia`: the supernova distance modulus and its uncertainty in magnitudes.
- `d_mpc`, `e_d_mpc`: the distance $d = 10^{\mathrm{DM}/5 - 5}$ Mpc and its uncertainty $d \ln 10 \, e/5$.
- `sep_arcsec`: the separation between the galaxy of Cosmicflows-4 and the SDSS spectrum.

`spectra/spec-<plate>-<mjd>-<fiber>.csv`: `wave_a`, the wavelength in vacuum in Angstrom; `flux` and `err`, the flux density and its uncertainty in units of 1e-17 erg/s/cm^2/Angstrom (`err` is empty where SDSS gives no inverse variance).

In the book: `refs/tully2023.yaml`, `refs/york2000.yaml` and `refs/almeida2023.yaml`.
