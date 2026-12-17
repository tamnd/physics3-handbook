# Numbers and data

This file gives the rules for every number in Physics 3.0: the constants and where they come from, the units, the significant figures, the uncertainties, and the data sets with their licences. Decision P8 says that every number is checked, and decision P12 that real data is kept and cited. This file says how.

## Constants

All constants come from one file, `constants.yaml` in physics3-handbook. The text never types a constant by hand; it writes `\const{G}` or `\const{m_e}` and `phb` puts in the value, the unit and the uncertainty in the form that the level asks for.

| Source | What it gives | Version |
| --- | --- | --- |
| The SI Brochure (BIPM, 9th edition, 2019, with its updates) | The seven defining constants with exact values: Δν_Cs, c, h, e, k, N_A, K_cd | Exact since 20 May 2019 |
| CODATA (NIST, the Committee on Data of the International Science Council) | The recommended values of the other fundamental constants: G, m_e, m_p, α, R_∞, and so on | CODATA 2022, published in 2024 |
| The Review of Particle Physics (Particle Data Group) | Masses, widths, lifetimes, mixing angles, couplings of particles | The latest edition when a volume is closed; the edition is named in the volume |
| IAU resolutions and the Astronomical Almanac | The astronomical unit (exact), nominal solar and planetary values, the parsec | IAU 2012 and 2015 resolutions |
| IERS conventions | Time scales, the rotation of the Earth | The current conventions |
| NIST Atomic Spectra Database | Atomic energy levels and lines | Read at closing time, with the date |

Each entry of `constants.yaml` has the symbol, the name, the value, the standard uncertainty (or `exact`), the unit, the source and the version. A test fetches the CODATA and PDG tables on the server once a month and opens an issue if a value changed; the change goes into the next release with a note. A volume prints the source and the version of its constants in the front matter.

## Quantities and units

`quantities.yaml` lists every quantity that the book uses: the symbol, the name, the dimension in the seven base dimensions of the ISQ (ISO 80000), the SI unit, and the volume that is its home (decision P6, one concept one home). The units check of `phb` uses it on every displayed equation and every worked example.

Rules of units in the text:

1. SI units throughout, with the SI prefixes. Other units appear where a field uses them, with the conversion at first use: the electronvolt in atomic, nuclear and particle physics; the parsec, the solar mass and the light-year in astronomy; natural units (ħ = c = 1) in H2 onward and in the volumes of R and A that use them; Gaussian units only where a classic source uses them, with the SI form beside them.
2. A number and its unit have a space between them (9.81 m/s²), set by `\qty{}` in the source.
3. A volume that uses natural units says so at the start of each chapter, and gives a table to put the units back.
4. Units are roman, quantities italic, as in ISO 80000.

## Significant figures and rounding

| Level | Rule |
| --- | --- |
| elementary | Whole numbers and simple fractions. Rounding is taught as "about" |
| middle | Decimal numbers; rounding to a stated place; the first ideas of "how sure are we" |
| high | Significant figures; the result has the figures that the least precise input allows; the uncertainty of a measurement as half the smallest division or the spread of repeats |
| undergraduate and above | A result is a value with its standard uncertainty: 9.807(3) m/s² or (9.807 ± 0.003) m/s². The uncertainty has one or two significant figures, and the value is rounded to match |

Worked examples keep full precision in the middle steps and round only at the end. `phb` computes each worked example from its inputs (the example block holds the inputs and the formula), and fails if the printed result does not match the computed one at the printed precision.

## Uncertainties

The book follows the Guide to the Expression of Uncertainty in Measurement (JCGM 100:2008, "the GUM") and its supplements. F2 Measurement and Uncertainty is the home: type A and type B evaluation, propagation, correlation, coverage factors, and the Monte Carlo method of the GUM supplement 1. Later volumes use F2 and do not teach it again. F6 Data Analysis for Physicists adds fits, the goodness of fit, residuals and the Bayesian form; in data labs from year 2 on, fits report the value, the uncertainty, the goodness of fit and the residuals, and the Bayesian form is used where a field uses it (cosmology, gravitational waves).

## Data sets

Each data lab has a folder `data/<code>/<name>/` with:

| File | What it holds |
| --- | --- |
| `fetch.py` | The script that downloads the data from its source, with the URL, the query and the date |
| `SHA256SUMS` | The checksum of each file, so that a change of the source shows |
| `LICENSE.md` | The licence of the data and the rules of use |
| `CITATION.md` | How to cite the data, and the papers that made it |
| `extract/` | A small extract (under 2 MB) kept in the repository, so that the lab works without the network |

Large data sets (GWOSC strain files, CERN Open Data, Planck maps, ERA5) are fetched on the server and kept in a cache outside the repository. The lab uses the extract by default and gives the full fetch as an option.

## The main data sources and their terms

The licence of each source is read and written in `LICENSE.md` when the first lab uses it; the table below is the starting list, to be confirmed at that time.

| Source | Data | Used in | Terms to confirm |
| --- | --- | --- | --- |
| JPL Horizons (NASA) | Ephemerides of planets, moons, comets, spacecraft | M1, A1, A9 | Public data of a US federal agency |
| NIST Atomic Spectra Database, NIST Chemistry WebBook | Spectral lines, energy levels, thermodynamic data | Q1, Q4, T1 | NIST data, with its citation rules |
| GWOSC (Gravitational Wave Open Science Center) | Strain data and event catalogues of LIGO, Virgo and KAGRA | R2, R5, X4 | Open licence named on the site, with the acknowledgement it asks for |
| Planck Legacy Archive (ESA) | Maps and power spectra of the cosmic microwave background | A8, A11 | ESA terms of the archive |
| Pantheon+ and later supernova compilations | Distances to type Ia supernovae | A3, A8, A14 | The licence of the release repository and the papers |
| CERN Open Data | Collision events of the LHC experiments, with the analysis software | H1, H6, H11 | Licence of each record |
| USGS Earthquake Hazards Program, IRIS | Earthquake catalogues and seismograms | B4, B10 | Public data, with the citation rules of each network |
| NOAA and Copernicus (ERA5) | Climate records, reanalysis | B2, B6, B11 | Public data for NOAA; the Copernicus licence for ERA5 |
| NASA Exoplanet Archive | Planet parameters, light curves | A1, A9, A17 | Public data, with its acknowledgement |
| Materials Project | Computed properties of materials | C1, C9 | The licence of the database |
| SDSS, Gaia (ESA) | Spectra, positions, parallaxes | A2, A7, A12 | The terms of each archive |

## Estimates

Order-of-magnitude estimates have their own rules, because they are a skill of physics and a part of most chapters from S7 on. F1 Estimation, Scaling and Dimensional Analysis is the home; the school volumes from S7 on give the first estimates. An estimate block gives the inputs as round numbers with their source, the result to one significant figure, and a check against a known value where one exists. `phb` checks the arithmetic and the units of estimate blocks like those of examples, with a tolerance of a factor of 3.

## Rules

1. No constant typed by hand. No data value typed by hand that a fetch script can give.
2. Every number in the text has a unit or is marked as a pure number.
3. Every data set has a licence that allows the use in an open book, or it is not used.
4. Every quoted measured value names its source and year.
5. A value that changes (a new PDG edition, a new Hubble constant) is changed in one place, and the release notes list the change.
