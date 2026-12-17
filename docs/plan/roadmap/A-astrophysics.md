# Shelf A: Astrophysics and cosmology

Shelf A holds the physics of the sky, from the first night of looking up to the research of December 2026 on dark energy, the first galaxies and the atmospheres of other worlds. It starts in year 1 with A1 Astronomy, an elective that a reader can take with M1 alone, where the reader measures the Sun, the planets and the nearest stars with a phone, a card with a pinhole and the public Gaia catalogue. Year 3 brings A2 Stars, which joins thermal physics and quantum physics to explain why stars shine, and year 4 brings A3 Galaxies and Cosmology, which reaches the expanding universe and its dark components. Six graduate volumes follow: A4 Observational Astronomy (the instruments and the data), A5 Radiative Processes (how light is made and carried), A6 Stellar Structure and Evolution, A7 Galactic Dynamics, A8 Cosmology and A9 Planetary Science and Exoplanets. Ten research volumes end the shelf: the early universe, the cosmic microwave background, galaxy surveys, dark matter, dark energy, galaxy formation, compact objects, exoplanet atmospheres, nuclear astrophysics, and the Sun and space weather. The shelf takes its mechanics from shelf M (M1, M3, M5), its thermal and statistical physics from shelf T (T1, T2), its quantum physics from shelf Q (Q1, Q3), its relativity from shelf R (R1, R3), its particle and nuclear physics from shelf H (H1, H4, H5), its electromagnetism and plasma physics from shelf E (E3, E4, E11) and its data methods from F6. It feeds E11 Space and Astrophysical Plasmas (which needs A3) and three volumes of shelf X: X4 Multi-Messenger Astrophysics (A16), X5 The Dark Sector across Physics (A13) and X9 Open Problems of Physics in 2026 (A14). Almost every volume works with public data: Gaia, SDSS, DESI, Planck, ACT, the NASA Exoplanet Archive, the Mikulski Archive for Space Telescopes (MAST), LIGO's GWOSC and the solar archives. The Lean parts tie to Mathlib and to Physlib (formerly PhysLean; github.com/leanprover-community/physlib, on Lean v4.36.0), whose folders `Physlib/Cosmology/FLRW`, `Physlib/ClassicalMechanics/OrbitalMechanics`, `Physlib/QuantumMechanics/Blackbody`, `Physlib/Thermodynamics` and `Physlib/Units` this shelf uses.

## Summary

| Code | Title | Level | Year | Pages | Milestone |
| --- | --- | --- | --- | --- | --- |
| A1 | Astronomy | undergraduate | 1 | 400 | The first rungs of the distance ladder and the Hubble law, measured from your own and public data |
| A2 | Stars | undergraduate | 3 | 440 | The main sequence explained from hydrostatic equilibrium, energy transport and fusion |
| A3 | Galaxies and Cosmology | undergraduate | 4 | 440 | Friedmann's equations fitted to supernova distances, and the evidence for dark matter |
| A4 | Observational Astronomy | graduate | | 400 | Raw frames and visibilities reduced to calibrated photometry, astrometry and images |
| A5 | Radiative Processes in Astrophysics | graduate | | 420 | Synchrotron, bremsstrahlung and Compton spectra derived and fitted to real sources |
| A6 | Stellar Structure and Evolution | graduate | | 450 | A stellar evolution code that evolves a star past the main sequence |
| A7 | Galactic Dynamics | graduate | | 450 | The Milky Way's mass and local dark matter density from Gaia with the Jeans equations |
| A8 | Cosmology | graduate | | 500 | ΛCDM built from first principles and fitted to CMB, BAO and supernova data |
| A9 | Planetary Science and Exoplanets | graduate | | 420 | Planets found and weighed in radial velocity and transit data, and their interiors modelled |
| A10 | The Early Universe | research | | 450 | Inflation's predictions for ns and r against the 2025 CMB bounds, and BBN against observed abundances |
| A11 | The Cosmic Microwave Background | research | | 400 | The Planck power spectrum reproduced from the maps, with the six ΛCDM parameters |
| A12 | Large-Scale Structure and Galaxy Surveys | research | | 420 | The BAO feature measured in public galaxy catalogues |
| A13 | Dark Matter | research | | 420 | A direct-detection limit and the neutrino fog computed from first principles |
| A14 | Dark Energy and the Expansion of the Universe | research | | 380 | The DESI DR2 hint of evolving dark energy and the Hubble tension, reproduced and tested |
| A15 | Galaxy Formation | research | | 420 | A semi-analytic model of galaxy growth confronted with JWST's first galaxies |
| A16 | Compact Objects and High-Energy Astrophysics | research | | 450 | The neutron-star mass-radius curve from the TOV equation, against NICER and heavy pulsars |
| A17 | Exoplanet Atmospheres and Habitability | research | | 380 | An atmospheric retrieval of a JWST spectrum, and the standards of evidence for biosignatures |
| A18 | Nuclear Astrophysics | research | | 380 | A reaction network that makes the elements, compared with solar abundances and kilonovae |
| A19 | The Sun and Space Weather | research | | 380 | The solar rotation profile from helioseismology, a dynamo model and a CME arrival forecast |

Totals: 19 volumes, 8,000 pages. Undergraduate: 3 volumes, 1,280 pages (year 1: 1 volume, 400 pages; year 3: 1 volume, 440 pages; year 4: 1 volume, 440 pages). Graduate: 6 volumes, 2,640 pages. Research: 10 volumes, 4,080 pages.

## Undergraduate

### A1 Astronomy

```yaml
code: A1
title: Astronomy
slug: astronomy
shelf: A
level: undergraduate
year: 1
prereqs: [M1]
math3: [math3:N1]
pages: 400
physh: ["Gravitation, Cosmology & Astrophysics"]
status: planned
```

**Why read it.** Every atom in your body was made in a star, and the sky above you is the oldest laboratory of physics. You learn how a few simple measurements, many of them made from your window with a phone, give the size of the Earth, the distance to the Sun and the stars, and the age of the universe.

**Milestone.** The first rungs of the distance ladder measured or computed by the reader: the size of the Earth from shadows, the distance to the Sun from Kepler's third law and a radar or transit scale, stellar distances from Gaia parallaxes, and the Hubble law fitted to galaxy spectra from SDSS, with an estimate of the age of the universe from 1/H₀.

**Chapters.** Part I The Solar System. 1 The sky from your window: why do the stars turn around one point? The celestial sphere, coordinates, sidereal and solar time. 2 Earth, Moon and Sun: how did Eratosthenes measure the Earth with a stick? Phases, eclipses, the sizes and distances of Aristarchus. 3 Planets and Kepler's laws: how did Kepler find ellipses in Tycho's numbers? Kepler's three laws, then Newton's gravity explains them (M1). 4 Light and telescopes: why build a bigger mirror? Aperture, resolution, magnitudes and the logarithm of the eye. 5 Spectra: how do astronomers know what a star is made of? Kirchhoff's laws, line spectra, the Doppler shift, Wien's law and the blackbody. Part II Stars. 6 Distances to the stars: how far is the nearest star? Parallax, the parsec, and the billion stars of Gaia. 7 The Sun as a star: what keeps the Sun shining for billions of years? Luminosity from the solar constant, the time scales of gravity and chemistry, and fusion as the answer. 8 The Hertzsprung-Russell diagram: why do most stars lie on one line? Colour, luminosity, binary-star masses and the mass-luminosity relation. 9 How stars die: what is left when a star runs out of fuel? White dwarfs, supernovae, neutron stars and black holes, first look. Part III The universe. 10 The Milky Way: where is the Sun in the galaxy? Star counts, the disk, and a rotation curve that hints at dark matter. 11 Galaxies and the Hubble law: why are galaxies moving away? Cepheids (Leavitt), Hubble's 1929 data and redshifts. 12 The Big Bang: what is the evidence? The cosmic microwave background, the light elements and the age of the universe. 13 Planets of other stars: how do you find a planet you cannot see? Transits and wobbles, and the question of life.

**Experiments.** Home labs: the shadow of a stick measured at local noon and shared with a reader in another city to repeat Eratosthenes; the diameter of the Sun from a pinhole image on a card (never look at the Sun directly); sunspot drawings from a projected image on five days to measure the Sun's rotation; the moons of Jupiter with binoculars on a tripod over a week, with their periods and distances giving the mass of Jupiter through Kepler's third law; a spectroscope from a piece of DVD or a diffraction grating in front of a phone camera, used on street lamps, a fluorescent tube and daylight to see line and continuous spectra; the sky brightness measured with the light sensor of phyphox, comparing a city and a dark site. Historic and public data: Tycho Brahe's Mars observations as used by Kepler; Leavitt's 1912 Cepheid periods; Hubble's 1929 velocity and distance table; Gaia DR3 parallaxes and photometry for an HR diagram of nearby stars (and Gaia DR4, released on 2 December 2026); SDSS galaxy spectra for redshifts; TESS light curves from MAST for a transit.

**Simulations.** `skychart`: computes the positions of the Sun, Moon and planets for a date and place; check: sunrise and sunset times against the NOAA solar calculator formulas. `orbits`: integrates two-body orbits; check: energy and angular momentum conserved to 10⁻⁸ and Kepler's third law for any eccentricity. `hrdiagram`: draws the HR diagram of a Gaia sample; check: the Sun's colour and luminosity fall on the main sequence. `hubblefit`: fits velocity against distance; check: Hubble's 1929 data give a slope near 500 km/s/Mpc, and modern SDSS and Cepheid data give near 70. `transit`: models a planet crossing a star; check: the depth equals (Rp/Rs)² for a uniform disk.

**Sources.** Ryden and Peterson, *Foundations of Astrophysics* (2010); Kutner, *Astronomy: A Physical Perspective* (2nd edition, 2003); Carroll and Ostlie, *An Introduction to Modern Astrophysics* (2nd edition, 2007), chapters 1 to 3 as a bridge to A2.

**Lean.** Lean boxes check the trigonometry of Eratosthenes and of parallax, the magnitude scale as a logarithm, and Kepler's third law from Newton's law for circular orbits. Physlib has the vis-viva equation (`Physlib/ClassicalMechanics/OrbitalMechanics/VisViva.lean`) and Planck's law (`Physlib/QuantumMechanics/Blackbody/PlancksLaw.lean`), which give Wien's law in chapter 5. Units of every displayed equation are checked with the units layer of ../43-lean.md (`Physlib/Units`).

**Links.** Uses math3:N1 Calculus and math3:S22 Statistics. Opens A2 Stars and A4 Observational Astronomy.

### A2 Stars

```yaml
code: A2
title: Stars
slug: stars
shelf: A
level: undergraduate
year: 3
prereqs: [A1, T1, Q1]
math3: []
pages: 440
physh: ["Gravitation, Cosmology & Astrophysics", "Nuclear Physics"]
status: planned
```

**Why read it.** A star is a ball of gas that holds itself up against its own gravity for billions of years. You learn to build that ball on paper from four equations, and you see thermal physics, quantum physics and nuclear physics work together in one object you can see every day.

**Milestone.** The main sequence explained: from hydrostatic equilibrium, the virial theorem, radiative and convective transport and the pp chain, the reader derives the mass-luminosity relation and the main-sequence lifetime, and checks them against Gaia's HR diagram and the masses of eclipsing binaries. The volume ends with the Chandrasekhar mass as a limit on white dwarfs.

**Chapters.** 1 What can be measured of a star? Luminosity, temperature, radius, mass and composition, and how each is found. 2 Stellar spectra: why do hot stars show weak hydrogen lines? Boltzmann and Saha equations explain the spectral sequence (Payne, 1925). 3 Light inside a star: how long does a photon take to escape the Sun? Opacity, the random walk of photons, the diffusion of radiation, limb darkening. 4 Hydrostatic equilibrium: how hot must the centre of the Sun be? Pressure balance and the virial theorem give the central temperature. 5 Energy transport: when does a star boil? Radiation, convection and the Schwarzschild criterion. 6 Nuclear fusion: how can protons fuse at only 15 million kelvin? Tunnelling, the Gamow peak, the pp chain and the CNO cycle. 7 Solar neutrinos: why did the Sun seem to send too few? Homestake, the solar neutrino problem and its resolution by neutrino oscillation (SNO, 2002). 8 Polytropes: can a star be solved with one equation? The Lane-Emden equation and its exact solutions. 9 The main sequence: why does a star ten times heavier live a thousand times shorter? Scaling relations for mass, luminosity, radius and lifetime. 10 Leaving the main sequence: why do old stars swell into giants? Shell burning, the helium flash, the horizontal branch. 11 Star clusters: how old is a cluster? Isochrones, the turn-off and cluster ages from Gaia data. 12 Pulsating stars: why does a Cepheid pulse? The kappa mechanism and the period-luminosity relation. 13 White dwarfs: what holds up a dead star? Electron degeneracy and the Chandrasekhar mass. 14 Supernovae and remnants: how does a massive star end? Core collapse, neutron stars and black holes, first look.

**Experiments.** Home labs: the solar constant from a black-painted can of water warming in sunlight, measured with a thermometer or a DS18B20 sensor on an Arduino, which gives the luminosity of the Sun; limb darkening from a projected image of the Sun photographed with a phone and analysed along a diameter; a spectroscope from a diffraction grating and a phone used on the Sun's reflected light (never direct) and on gas lamps to identify lines; the period of a bright variable star such as Delta Cephei estimated by eye against comparison stars over a few weeks, with a group of readers sharing estimates. Historic and public data: Cecilia Payne's 1925 analysis of stellar spectra; Homestake chlorine data and the SNO results of 2002; Borexino's measurement of pp neutrinos (2014) and CNO neutrinos (2020); the AAVSO International Database for light curves of Delta Cephei, Mira and Betelgeuse during the Great Dimming of 2019 and 2020; Gaia DR3 colour-magnitude diagrams of open clusters such as the Pleiades and M67; masses and radii of detached eclipsing binaries from published catalogues.

**Simulations.** `saha`: computes the ionisation and excitation of hydrogen in a stellar atmosphere; check: the Balmer lines peak near 10,000 K, as in the spectral sequence. `laneemden`: integrates the Lane-Emden equation; check: the exact solutions for n = 0, 1 and 5. `ppchain`: computes the energy release and rates of the pp chain; check: 26.7 MeV per helium nucleus, of which the neutrinos carry away a small fraction. `toystar`: solves the four structure equations with simple opacity and energy laws by shooting; check: the mass-luminosity slope lies between 3 and 4 for Sun-like stars, and the model of one solar mass gives the right order of magnitude for L and R. `isochrone`: fits a cluster turn-off with published isochrones; check: the ages of the Pleiades and M67 against the literature.

**Sources.** Carroll and Ostlie, *An Introduction to Modern Astrophysics* (2nd edition, 2007); Prialnik, *An Introduction to the Theory of Stellar Structure and Evolution* (2nd edition, 2010); LeBlanc, *An Introduction to Stellar Astrophysics* (2010).

**Lean.** Lean boxes check the exact solutions of the Lane-Emden equation for n = 0 and n = 1, the algebra of the virial theorem for a self-gravitating sphere (Physlib has a virial theorem for Newtonian systems in `Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Virial.lean`), the Saha equation as a law of mass action, and the Stefan-Boltzmann law from Planck's law (`Physlib/QuantumMechanics/Blackbody/PlancksLaw.lean`) with the integral ζ(4) = π⁴/90 from Mathlib (`hasSum_zeta_four` in `Mathlib/NumberTheory/ZetaValues.lean`). Opacities and reaction rates come from tables and have little support. Units are checked as in ../43-lean.md.

**Links.** Uses math3:N4 Ordinary Differential Equations and math3:N2 Multivariable Calculus. Opens A3 Galaxies and Cosmology, A5 Radiative Processes in Astrophysics and A9 Planetary Science and Exoplanets.

### A3 Galaxies and Cosmology

```yaml
code: A3
title: Galaxies and Cosmology
slug: galaxies-and-cosmology
shelf: A
level: undergraduate
year: 4
prereqs: [A2, R1]
math3: []
pages: 440
physh: ["Gravitation, Cosmology & Astrophysics"]
status: planned
```

**Why read it.** The universe is expanding, most of its matter is invisible, and its expansion speeds up. You learn the evidence for each of these claims from the data itself, and you fit the model of the whole universe with a few hundred lines of code.

**Milestone.** The Friedmann equations derived from a Newtonian argument and from the FLRW metric, then fitted to the public Pantheon+ supernova distances to show that the expansion accelerates; and rotation curves of the SPARC sample fitted with a disk and a dark halo to show that galaxies need dark matter.

**Chapters.** Part I Galaxies. 1 The Milky Way: how do you map a galaxy from inside it? Star counts, dust, the disk, bulge and halo, and the 21 cm line. 2 Stellar populations: why are old stars poor in metals? Population I and II and the chemical history of the galaxy. 3 Rotation curves: why don't outer stars slow down? Rubin's curves and the case for dark matter in galaxies. 4 Kinds of galaxies: why are some galaxies spirals and some ellipticals? Morphology, the Tully-Fisher and Faber-Jackson relations. 5 Active galaxies: what can outshine a whole galaxy? Quasars, supermassive black holes and the Eddington limit, first look. 6 Clusters and lensing: how much does a cluster weigh? The virial mass (Zwicky), hot gas, and gravitational lensing. Part II The expanding universe. 7 The distance ladder: how do you measure a billion light years? Cepheids, the tip of the red giant branch and Type Ia supernovae. 8 Expansion: what does it mean for space to expand? The scale factor, redshift, the FLRW metric (R1 gives the special relativity this needs). 9 The Friedmann equations: what decides the fate of the universe? Matter, radiation and a cosmological constant. 10 Acceleration: why did supernovae surprise everyone in 1998? Distance moduli, the Pantheon+ fit, the age of the universe. 11 The hot Big Bang: how hot was the early universe? Thermal history and Big Bang nucleosynthesis. 12 The cosmic microwave background: what is this light? Recombination, the blackbody spectrum, the acoustic peaks first seen. 13 Structure: how did galaxies grow from small ripples? Gravitational instability and the cosmic web, first look. 14 Open questions: what are dark matter and dark energy, and why do two ways of measuring H₀ disagree?

**Experiments.** Home and club labs: the 21 cm line of the Milky Way detected with a horn antenna, a low-noise amplifier and a software-defined radio dongle, built by a group of readers, which gives a rotation curve of the inner galaxy; the redshift of a bright quasar or galaxy measured by the reader from an SDSS spectrum. Public data: the SPARC rotation curves (Lelli, McGaugh and Schombert, 2016); the Pantheon+ supernova distances (2022); SDSS galaxy spectra and images; Planck maps and the COBE FIRAS spectrum from the Planck Legacy Archive and NASA's LAMBDA archive; Hubble's 1929 data and Zwicky's 1933 Coma cluster estimate as historic cases.

**Simulations.** `rotcurve`: fits rotation curves with a stellar disk, gas and a dark halo; check: the Keplerian fall-off for a point mass and the flat curve for an isothermal sphere. `friedmann`: integrates the Friedmann equation for any mix of components; check: a ∝ t^(2/3) and age 2/(3H₀) for a matter-only universe, a ∝ t^(1/2) for radiation. `snfit`: fits the Pantheon+ distances for Ωm in a flat ΛCDM model; check: the result agrees with the published Pantheon+ value within its error. `bbn`: follows the neutron-to-proton ratio through freeze-out and decay; check: a helium mass fraction near 0.25. `lens`: computes the images of a point lens; check: the Einstein radius formula.

**Sources.** Ryden, *Introduction to Cosmology* (2nd edition, 2017); Sparke and Gallagher, *Galaxies in the Universe* (2nd edition, 2007); Schneider, *Extragalactic Astronomy and Cosmology* (2nd edition, 2015).

**Lean.** Physlib supports this volume well. Its folder `Physlib/Cosmology/FLRW` has the FLRW metric, the Friedmann equations and their solutions (`FriedmannSolution.lean`), the age of the universe (`Age.lean`), the density parameters (`DensityParameters.lean`), cosmological distances (`Distances.lean`) and the special cases of Einstein-de Sitter, radiation domination and de Sitter space. Lean boxes cite these for chapters 8 to 10. The fits and the thermal history are numerical and get written reasons. Units are checked as in ../43-lean.md.

**Links.** Uses math3:N4 Ordinary Differential Equations and math3:C5 Data Analysis. Opens A7 Galactic Dynamics, A8 Cosmology and E11 Space and Astrophysical Plasmas.

## Graduate

### A4 Observational Astronomy

```yaml
code: A4
title: Observational Astronomy
slug: observational-astronomy
shelf: A
level: graduate
prereqs: [A1, E3, F8]
math3: []
pages: 400
physh: ["Gravitation, Cosmology & Astrophysics", "Atomic, Molecular & Optical"]
status: planned
state: 2026-12
```

**Why read it.** Every number in astrophysics comes from a detector, a telescope and a chain of corrections. You learn that chain end to end, from photons and noise to calibrated catalogues and images, so that you can use any archive and judge any error bar.

**Milestone.** The reader reduces real raw data to science: CCD frames from a public archive to calibrated photometry and astrometry with a full error budget, and radio interferometer visibilities to an image by aperture synthesis and deconvolution.

**Chapters.** 1 Photons and noise: how faint can you see? Poisson statistics, the CCD equation and the signal-to-noise ratio. 2 Telescopes: what limits a telescope's image? Optical designs, aberrations, diffraction and the point-spread function. 3 The atmosphere: why do stars twinkle? Kolmogorov turbulence, the Fried parameter, seeing and adaptive optics. 4 Detectors: how does a pixel count photons? CCD and CMOS sensors, infrared arrays, bolometers and photon counters. 5 Photometry: how bright is a star, exactly? Bias, dark and flat-field corrections, aperture and PSF photometry, zero points. 6 Astrometry: where is the star, to a microarcsecond? World coordinate systems, proper motion and the scanning method of Gaia. 7 Spectroscopy: how do you measure a velocity to a metre per second? Spectrograph design, resolution, wavelength calibration and the limits of radial-velocity precision. 8 Radio astronomy: how does a dish measure temperature? Antennas, receivers, system temperature and the radiometer equation. 9 Interferometry: how can separate dishes act as one telescope? The van Cittert-Zernike theorem, aperture synthesis, CLEAN and very long baseline interferometry, up to the Event Horizon Telescope. 10 High-energy astronomy: how do you focus an X-ray? Grazing-incidence optics, photon counting and the response matrix. 11 Time-domain astronomy: how do you find a period in uneven data? Periodograms, transients and alert streams. 12 Surveys and archives: how do you combine a billion sources? Catalogues, cross-matching, selection effects and the Virtual Observatory. 13 Space observatories: why go to space? The designs of JWST, Gaia, Euclid and Roman, and what each one measures.

**Experiments.** A bench measurement: the gain and read noise of a phone or USB camera sensor from a photon transfer curve, using a flat screen as a light source. Real data: Gaia DR3 and DR4 (released 2 December 2026) through the ESA Gaia archive; SDSS DR19 and DR20 (public on 30 July 2026) imaging and spectra; HST and JWST frames from MAST; Chandra X-ray events from the Chandra Data Archive; ZTF public light curves; radio visibilities of a bright source from the NRAO archive; the public Event Horizon Telescope data of M87 (2019 release). The reader measures the seeing in a sequence of short exposures, reduces a field to a colour-magnitude diagram and matches it with Gaia, and makes an image from visibilities.

**Simulations.** `snr`: an exposure-time calculator; check: limits of the CCD equation for bright and faint sources. `phasescreen`: makes Kolmogorov phase screens and the images they blur; check: the phase structure function has slope 5/3 and the seeing width matches λ/r₀. `aperphot`: aperture and PSF photometry; check: injected stars are recovered with the predicted error. `synth`: an aperture-synthesis imager with CLEAN; check: point sources and a Gaussian are recovered from simulated visibilities. `lomb`: the Lomb-Scargle periodogram; check: injected periods are recovered, and the false-alarm level agrees with simulation.

**Recent research.** JWST was launched on 25 December 2021. Gaia ended science observations on 15 January 2025, and Gaia DR4, with 66 months of data and epoch astrometry and photometry, was released on 2 December 2026. Euclid was launched on 1 July 2023, released its quick release Q1 on 19 March 2025 and its DR1 foundation data on 12 November 2026. The Vera C. Rubin Observatory showed its first images on 23 June 2025, and its ten-year Legacy Survey of Space and Time (LSST) began on the night of 29 June 2026. The Nancy Grace Roman Space Telescope was launched on 30 August 2026, and its first images were released on 7 December 2026. The Event Horizon Telescope imaged M87* (2019) and Sgr A* (2022). Open problems: calibration at the 0.1 percent level for cosmology, crowded-field photometry, the scale of alert streams, and the joint analysis of surveys with different point-spread functions.

**Sources.** Howell, *Handbook of CCD Astronomy* (2nd edition, 2006); Thompson, Moran and Swenson, *Interferometry and Synthesis in Radio Astronomy* (3rd edition, 2017); Ivezić, Connolly, VanderPlas and Gray, *Statistics, Data Mining, and Machine Learning in Astronomy* (2014).

**Lean.** Mathlib has the Fourier transform and its inversion (`Mathlib/Analysis/Fourier/FourierTransform.lean`, `Mathlib/Analysis/Fourier/Inversion.lean`), so Lean boxes state the van Cittert-Zernike theorem as a Fourier relation and the convolution theorem behind the point-spread function. Mathlib's Gaussian distributions (`Mathlib/Probability/Distributions/Gaussian`) support the error propagation of chapter 1. Instruments, detectors and calibration have little support, because they rest on measured response functions, not theorems. Units are checked as in ../43-lean.md.

**Links.** Uses math3:N8 Fourier Analysis, math3:C6 Signal Processing and math3:P2 Statistics. It opens no volume in the catalogue; every research volume of the shelf uses its methods.

### A5 Radiative Processes in Astrophysics

```yaml
code: A5
title: Radiative Processes in Astrophysics
slug: radiative-processes-in-astrophysics
shelf: A
level: graduate
prereqs: [A2, E4, Q3]
math3: []
pages: 420
physh: ["Gravitation, Cosmology & Astrophysics", "Atomic, Molecular & Optical", "Plasma Physics"]
status: planned
state: 2026-12
```

**Why read it.** Almost all that is known of the universe arrives as light. You learn how each kind of source makes its light and how the light changes on its way to you, so that a spectrum tells you a temperature, a density, a magnetic field or the energy of a particle.

**Milestone.** The spectra of bremsstrahlung, synchrotron radiation and inverse Compton scattering derived from the fields of moving charges and the transfer equation, and fitted to real data: the broadband spectrum of the Crab Nebula and the X-ray spectrum of a galaxy cluster.

**Chapters.** 1 The radiation field: what does a telescope measure? Intensity, flux, energy density and the equation of radiative transfer. 2 Solving the transfer equation: why is the Sun's edge darker? Optical depth, source functions, the Eddington approximation and limb darkening. 3 Thermal radiation: when is light a blackbody? Kirchhoff's law, Einstein coefficients and detailed balance. 4 Radiation from moving charges: how does a charge radiate? Larmor's formula and the Liénard-Wiechert fields recalled from E4, with relativistic beaming. 5 Bremsstrahlung: why does hot gas glow in X-rays? Free-free emission and absorption, and the X-ray spectrum of a cluster. 6 Synchrotron radiation: how do astronomers see magnetic fields in space? The single-particle spectrum, power-law electrons, self-absorption and polarisation. 7 Compton scattering: how can photons gain energy from electrons? Inverse Compton, Comptonisation, the Kompaneets equation and the Sunyaev-Zeldovich effect. 8 Plasma effects: why do radio pulses arrive late at low frequency? Dispersion measure, Faraday rotation and scintillation. 9 Atomic lines: what shapes a spectral line? Oscillator strengths, natural, Doppler and pressure broadening, the Voigt profile and curves of growth. 10 Molecules and the 21 cm line: how do cold clouds shine? Rotational and vibrational lines, the hyperfine line of hydrogen, masers and non-LTE populations. 11 Dust: why is the galaxy dark in visible light and bright in the infrared? Absorption, scattering and thermal emission of grains. 12 Polarisation: what does a polarised photon tell you? Stokes parameters and their transfer. 13 Fitting spectra: how do you get physics out of a spectrum? Forward models, response matrices and likelihoods.

**Experiments.** Real data: the gamma-ray spectrum of the Crab from the Fermi LAT public data (Fermi Science Support Center); X-ray spectra of a galaxy cluster from the Chandra Data Archive; dispersion and rotation measures of pulsars from the ATNF Pulsar Catalogue; the HI4PI all-sky 21 cm survey (2016); Planck SZ cluster catalogues from the Planck Legacy Archive; atomic data from the NIST Atomic Spectra Database. A bench analogue: the 21 cm receiver of A3, used here to measure the brightness temperature and optical depth of hydrogen clouds.

**Simulations.** `transfer`: solves the transfer equation in a slab and a plane-parallel atmosphere; check: the analytic slab solution and the Eddington limb-darkening law. `synchro`: computes synchrotron spectra of a power-law electron population; check: the spectral index (p - 1)/2 and the self-absorbed slope 5/2. `compton`: a Monte Carlo of photons in a hot electron cloud; check: the mean energy gain per scattering and the Compton y parameter against the Kompaneets results. `voigt`: computes Voigt profiles and curves of growth; check: normalisation and the Gaussian and Lorentzian limits. `rmsynth`: Faraday rotation measure synthesis; check: an injected rotation measure is recovered.

**Recent research.** The Sunyaev-Zeldovich effect became a survey tool: Planck, ACT and SPT have each published cluster catalogues selected by it. Fast radio bursts, first reported by Lorimer and collaborators in 2007, use the dispersion measure as a probe of the ionised gas between galaxies, and a burst from the Galactic magnetar SGR 1935+2154 in 2020 tied some bursts to magnetars. The Event Horizon Telescope mapped the polarisation of the ring around M87* (2021), which measures the magnetic field near the horizon. JWST's spectrographs give mid-infrared spectra of dust and molecules at high resolution. Open problems: the radiation of relativistic magnetised plasmas near black holes, the origin of the radio emission of fast radio bursts, and the properties of dust in the early universe.

**Sources.** Rybicki and Lightman, *Radiative Processes in Astrophysics* (1979); Draine, *Physics of the Interstellar and Intergalactic Medium* (2011); Longair, *High Energy Astrophysics* (3rd edition, 2011).

**Lean.** Physlib states Planck's law (`Physlib/QuantumMechanics/Blackbody/PlancksLaw.lean`), and Lean boxes derive the Stefan-Boltzmann and Wien laws from it with `hasSum_zeta_four` from Mathlib. The formal solution of the transfer equation in a slab is a linear ODE (`Mathlib/Analysis/ODE`), and Lean boxes check it. The synchrotron spectrum needs the modified Bessel function K₅/₃ and its asymptotics, which Mathlib does not have, so that chapter has little support. Units are checked as in ../43-lean.md.

**Links.** Uses math3:N23 Special Functions, Asymptotics and Approximation and math3:N8 Fourier Analysis. Opens A6 Stellar Structure and Evolution and A17 Exoplanet Atmospheres and Habitability.

### A6 Stellar Structure and Evolution

```yaml
code: A6
title: Stellar Structure and Evolution
slug: stellar-structure-and-evolution
shelf: A
level: graduate
prereqs: [A5]
math3: []
pages: 450
physh: ["Gravitation, Cosmology & Astrophysics", "Nuclear Physics", "Fluid Dynamics"]
status: planned
state: 2026-12
```

**Why read it.** A2 showed why stars shine. This volume shows how a star changes over its life, with the same tools that professional stellar codes use. You write a small stellar evolution code yourself, and you test it against the Sun's interior as helioseismology measures it.

**Milestone.** A stellar evolution code written by the reader (Henyey method, simple opacity and network) that evolves stars of 1 and 5 solar masses from the zero-age main sequence to core helium burning, with tracks compared with the open-source code MESA, with Gaia cluster diagrams and with the sound speed of the solar interior.

**Chapters.** Part I The structure equations. 1 The equations of a star: what four equations hold a star together? Mass, momentum, energy and transport, with boundary conditions. 2 The equation of state: what happens when electrons crowd together? Ideal gas, radiation pressure, ionisation and degeneracy. 3 Opacity: why is the Sun's interior opaque? Bound-bound, bound-free, free-free and electron scattering opacity, Kramers' laws and the OPAL tables. 4 Nuclear reactions: how fast does a star burn? Rates, screening and energy generation for hydrogen and helium burning. 5 Convection: how does a star mix? Mixing-length theory, overshooting and its uncertainties. 6 Numerical methods: how do you solve a star? The Henyey relaxation method and time stepping. Part II Stellar lives. 7 Star formation and the pre-main sequence: how does a cloud become a star? Hayashi tracks and the approach to the main sequence. 8 The standard solar model: how well is the Sun's interior known? Calibration, neutrino fluxes and the solar abundance problem. 9 After the main sequence: why does a star become a red giant? Shell burning, the mirror principle, the helium flash and the horizontal branch. 10 The asymptotic giant branch: where do carbon and dust come from? Thermal pulses, dredge-up and mass loss. 11 Massive stars: how does an iron core form? Late burning stages, winds, rotation and the approach to collapse. 12 White dwarfs: how does a dead star cool? Mestel's cooling law, crystallisation and white-dwarf ages. 13 Asteroseismology: how do you see inside a star? Oscillation modes, the large and small frequency separations, and red-giant cores from Kepler data. 14 Binary stars: how does a companion change a star's life? Roche lobes, mass transfer and common envelopes.

**Experiments.** Real data: the open-source code MESA (Paxton et al., 2011, and later papers) and its published tracks as a reference; Gaia DR3 and DR4 colour-magnitude diagrams of clusters and of the white-dwarf cooling sequence; Kepler and TESS light curves from MAST for asteroseismology; the APOKASC catalogue of red giants with seismic and spectroscopic parameters; helioseismic frequencies from GONG and from SDO/HMI through the Joint Science Operations Center (JSOC); Borexino solar neutrino fluxes; AAVSO light curves of Betelgeuse.

**Simulations.** `henyey`: a stellar structure and evolution code; check: the n = 3 polytrope (Eddington's standard model) and the luminosity and radius of a calibrated solar model. `eos`: the equation of state with partial degeneracy; check: the ideal-gas and fully degenerate limits. `mlt`: mixing-length convection; check: the adiabatic gradient in the efficient limit. `wdcool`: white-dwarf cooling; check: Mestel's law L ∝ t^(-7/5). `pulse`: adiabatic radial and non-radial oscillation modes of a model; check: the published frequencies of a polytrope and the asymptotic large separation.

**Recent research.** Borexino detected neutrinos from the CNO cycle in the Sun (2020), the first direct evidence of that cycle. The solar abundance problem, a mismatch between helioseismology and lower spectroscopic abundances of heavy elements found in 2009, remains debated after later abundance revisions. Gaia's white-dwarf cooling sequence showed the energy released by crystallisation (Tremblay et al., Nature, 2019). Kepler asteroseismology measured the rotation of red-giant cores (2012), which turned out much slower than models predicted. Betelgeuse's Great Dimming of 2019 and 2020 was explained by dust ejected from the star (Montargès et al., Nature, 2021), and in 2025 Gemini speckle imaging gave a probable detection of a close companion (Howell et al., Astrophysical Journal Letters, 2025). Open problems: convection and mixing in one-dimensional models, the transport of angular momentum, mass loss of massive stars, and the 12C(α,γ)16O rate.

**Sources.** Kippenhahn, Weigert and Weiss, *Stellar Structure and Evolution* (2nd edition, 2012); Hansen, Kawaler and Trimble, *Stellar Interiors* (2nd edition, 2004); Aerts, Christensen-Dalsgaard and Kurtz, *Asteroseismology* (2010).

**Lean.** Mathlib has existence and uniqueness of ODE solutions (`Mathlib/Analysis/ODE/PicardLindelof.lean`) and Grönwall bounds, which Lean boxes use for the structure equations near the centre. The polytrope solutions and the virial theorem (Physlib, `Physlib/ClassicalMechanics/PointParticle/NewtonianSystem/Virial.lean`) are checked. Physlib's thermodynamics folder has the ideal gas (`Physlib/Thermodynamics/IdealGas`). Opacities, reaction networks and convection models have little support, because they rest on tables and on a phenomenological theory. Units are checked as in ../43-lean.md.

**Links.** Uses math3:N4 Ordinary Differential Equations, math3:C1 Numerical Analysis and math3:C3 Numerical Linear Algebra. Opens A16 Compact Objects and High-Energy Astrophysics, A18 Nuclear Astrophysics and A19 The Sun and Space Weather.

### A7 Galactic Dynamics

```yaml
code: A7
title: Galactic Dynamics
slug: galactic-dynamics
shelf: A
level: graduate
prereqs: [A3, M3, F6]
math3: []
pages: 450
physh: ["Gravitation, Cosmology & Astrophysics", "Nonlinear Dynamics", "Statistical Physics & Thermodynamics"]
status: planned
state: 2026-12
```

**Why read it.** A galaxy is a gas of a hundred billion stars that almost never collide. You learn the mechanics of such a system, and you use it with the Gaia catalogue to weigh the Milky Way, to measure the dark matter near the Sun and to read the history of the galaxy in the orbits of its stars.

**Milestone.** The Jeans equations applied to Gaia and APOGEE data to measure the circular velocity curve of the Milky Way and the local density of dark matter, with an honest error budget; and the Gaia phase spiral and the debris of Gaia-Enceladus read as signs of a disturbed galaxy.

**Chapters.** Part I Orbits. 1 Potentials: what is the gravity of a disk or a halo? Potential theory, Poisson's equation and standard models. 2 Orbits in galaxies: what shapes do star paths take? Integrals of motion, epicycles, resonances and chaotic orbits. 3 Action-angle variables: how do you label an orbit? Actions as adiabatic invariants and the use of actions in Gaia data. Part II Equilibria. 4 The collisionless Boltzmann equation: when can you ignore encounters? Relaxation time, the Jeans theorem and distribution functions. 5 The Jeans equations: how do you weigh a galaxy from velocities? Moments of the Boltzmann equation, mass modelling and the mass-anisotropy degeneracy. 6 Models of galaxies and halos: what is the density of a dark halo? Isothermal, Plummer, Hernquist and NFW profiles. Part III Stability and evolution. 7 Disk stability: why don't disks fragment? The Toomre Q criterion and swing amplification. 8 Spirals and bars: what makes a spiral pattern? Density waves, transient spirals and bar dynamics. 9 Encounters and friction: how do satellites sink? Dynamical friction (Chandrasekhar) and tidal stripping. 10 Star clusters: why do clusters evaporate? Two-body relaxation, core collapse and mass segregation. 11 Tidal streams: what can a broken cluster tell you? Streams as probes of the halo's shape and of dark substructure. 12 The Milky Way after Gaia: what has Gaia changed? The rotation curve, the local dark matter density, Gaia-Enceladus and the phase spiral. 13 Dark matter and modified gravity: can dynamics tell them apart? The radial acceleration relation, MOND and the tests that separate the two.

**Experiments.** Real data: Gaia DR3 and DR4 astrometry and radial velocities; APOGEE spectra and abundances from SDSS; the SPARC rotation curves; published positions and velocities of the GD-1 stream and of globular clusters. The reader measures the Oort constants, fits the Jeans equations in the solar neighbourhood, finds the phase spiral in vertical position and velocity, and selects the debris of Gaia-Enceladus by energy and angular momentum.

**Simulations.** `orbit3d`: integrates orbits in axisymmetric and barred potentials with a symplectic integrator; check: energy and Jacobi integral conserved, and epicycle frequencies against the formula. `nbody`: a tree code for collisionless systems; check: a Plummer sphere stays in virial equilibrium and the relaxation time scales as N/ln N. `jeansfit`: fits Jeans models to tracer data; check: recovers the parameters of mock data drawn from a known distribution function. `toomre`: the stability of a sheared disk of particles; check: the onset of instability near Q = 1. `stream`: models a tidal stream in a given potential; check: the stream follows the orbit to the expected precision.

**Recent research.** Gaia DR2 (2018) revealed the remnant of a major merger, Gaia-Enceladus or the Gaia Sausage (Helmi et al., Nature, 2018; Belokurov et al., 2018), and a spiral in the vertical phase space of the disk (Antoja et al., Nature, 2018). Gaia DR3 (2022) added radial velocities for about 33 million stars, and Gaia DR4 (2 December 2026) adds epoch astrometry. The radial acceleration relation (McGaugh, Lelli and Schombert, 2016) linked the observed and the baryonic accelerations in galaxies. Open problems: the shape and mass of the Milky Way's halo, the effect of the Large Magellanic Cloud on the outer halo, the dynamics of the bar, and the use of streams to detect small dark halos.

**Sources.** Binney and Tremaine, *Galactic Dynamics* (2nd edition, 2008); Binney and Merrifield, *Galactic Astronomy* (1998); Sparke and Gallagher, *Galaxies in the Universe* (2nd edition, 2007).

**Lean.** Mathlib has the Laplacian (`Mathlib/Analysis/InnerProductSpace/Laplacian.lean`) and harmonic functions, so Lean boxes check the potentials of standard models against Poisson's equation. Physlib's classical mechanics folder supports the Hamiltonian form of orbits and the virial theorem. Liouville's theorem in the form needed for the collisionless Boltzmann equation, and action-angle variables, are not in Mathlib, so those chapters get written reasons. Units are checked as in ../43-lean.md.

**Links.** Uses math3:N10 Dynamical Systems, math3:C8 Classical Mechanics and math3:G16 Symplectic Geometry. Opens A15 Galaxy Formation.

### A8 Cosmology

```yaml
code: A8
title: Cosmology
slug: cosmology
shelf: A
level: graduate
prereqs: [A3, R3, T2]
math3: [math3:C15]
pages: 500
physh: ["Gravitation, Cosmology & Astrophysics", "Particles & Fields"]
status: planned
state: 2026-12
```

**Why read it.** The standard model of cosmology fits the whole observable universe with six numbers. You learn where each number comes from, you compute the predictions yourself, and you fit them to the same data that the large collaborations use.

**Milestone.** ΛCDM built from first principles and fitted to data: the thermal history and Big Bang nucleosynthesis, recombination, linear perturbations and the transfer function, the shape of the CMB and matter power spectra, and a Markov chain Monte Carlo fit of the six parameters to compressed Planck, DESI BAO and supernova likelihoods.

**Chapters.** Part I The smooth universe. 1 The FLRW universe: what does homogeneity allow? The metric, redshift and the cosmological distances. 2 Dynamics: what drives the expansion? The Friedmann equations, the components and their equations of state. 3 Thermal history: when did the universe cool through each threshold? Equilibrium, decoupling and entropy conservation. 4 Big Bang nucleosynthesis: why is a quarter of the baryons helium? The neutron-to-proton ratio, the deuterium bottleneck and the abundances. 5 Recombination: when did the universe become transparent? The Saha and Peebles equations and the last-scattering surface. 6 Relics: how much dark matter would freeze out? Boltzmann equations for relic abundances and neutrino decoupling. 7 Inflation: why is the universe so flat and uniform? The horizon problem and slow roll, first treatment (A10 goes further). Part II The perturbed universe. 8 Newtonian growth: how do small lumps grow? The growth factor and the Jeans scale. 9 Relativistic perturbations: what is a gauge? Scalar, vector and tensor modes, and gauge-invariant variables. 10 The Boltzmann hierarchy: how do photons, neutrinos and matter evolve together? The coupled equations and their numerical solution. 11 CMB anisotropies: where do the acoustic peaks come from? Tight coupling, damping and the line-of-sight integral. 12 The matter power spectrum: what sets its shape? The transfer function, baryon acoustic oscillations and massive neutrinos. Part III Confronting data. 13 Statistics for cosmology: how do you fit a universe? Likelihoods, MCMC, Fisher matrices and model comparison. 14 The state of ΛCDM: where does it fit and where does it strain? Gravitational lensing, the Hubble tension and the DESI hint of evolving dark energy.

**Experiments.** Real data: Planck maps, power spectra and likelihoods from the Planck Legacy Archive; the DESI BAO measurements of DR1 (2024) and DR2 (2025) as published, and DESI public data; the Pantheon+ and DES five-year supernova samples; SDSS BOSS and eBOSS clustering catalogues; primordial deuterium and helium measurements as summarised in the PDG review of Big Bang nucleosynthesis. The public Boltzmann codes CAMB and CLASS are used as references for the reader's own code.

**Simulations.** `friedmann`: background evolution and distances for any model; check: the Einstein-de Sitter and de Sitter solutions exactly. `bbn`: a small nuclear network through nucleosynthesis; check: the helium mass fraction near 0.247 and deuterium within the published range for the Planck baryon density. `recomb`: the Peebles three-level atom; check: last scattering near z = 1090. `growth`: the linear growth factor; check: D ∝ a for matter domination and the published fit for ΛCDM. `boltzmann`: a simplified Boltzmann code for photons, baryons and cold dark matter; check: the first acoustic peak near multipole 220 and the matter transfer function against CAMB. `mcmc`: a Metropolis-Hastings sampler with convergence tests; check: recovers the parameters of mock data and the published Planck ΛCDM values from the compressed likelihood.

**Recent research.** Planck's final results (2018) fixed the six ΛCDM parameters to the percent level. DESI's first BAO results (April 2024) and its DR2 results (19 March 2025), from more than 14 million galaxies and quasars, gave a preference for evolving dark energy (w₀ > -1, wₐ < 0) of 3.1σ with the CMB and 2.8σ to 4.2σ when supernova samples are added. ACT DR6 (2025) and SPT-3G (2025) confirmed the Planck picture from the ground, with H₀ near 67 to 68 km/s/Mpc. The distance ladder gives H₀ near 73 km/s/Mpc, the Hubble tension. The KiDS-Legacy weak-lensing analysis (Wright et al., 2025) found S₈ = 0.815 (+0.016, -0.021), in agreement with Planck, which removed most of the earlier S₈ tension. A14 treats these results in depth.

**Sources.** Dodelson and Schmidt, *Modern Cosmology* (2nd edition, 2020); Weinberg, *Cosmology* (2008); Baumann, *Cosmology* (2022).

**Lean.** Physlib supports the background well: `Physlib/Cosmology/FLRW` has the Friedmann solutions, the age, density parameters, conformal time, distances, energy conditions and the special cases, and `PhyslibAlpha/Cosmology/FLRW/LinearGrowth.lean` has the linear growth equation. Lean boxes cite these for Part I and chapter 8. The Boltzmann hierarchy and the perturbation theory of Part II have little support, since Physlib does not yet treat perturbed metrics. Mathlib's ODE theory gives existence of solutions. Units are checked as in ../43-lean.md.

**Links.** Uses math3:C15 General Relativity, math3:P7 Mathematical Statistics and math3:C13 Monte Carlo Methods. Opens A10 The Early Universe, A11 The Cosmic Microwave Background, A12 Large-Scale Structure and Galaxy Surveys, A13 Dark Matter and A15 Galaxy Formation.

### A9 Planetary Science and Exoplanets

```yaml
code: A9
title: Planetary Science and Exoplanets
slug: planetary-science-and-exoplanets
shelf: A
level: graduate
prereqs: [A2, M5, F6]
math3: []
pages: 420
physh: ["Gravitation, Cosmology & Astrophysics", "Fluid Dynamics"]
status: planned
state: 2026-12
```

**Why read it.** Before 1992 no planet was known outside the Solar System; in 2025 the count of confirmed exoplanets passed six thousand. You learn the physics of planets from the Solar System outward: how they form, what they are made of, and how to find and weigh a planet that you will never see.

**Milestone.** Planets found and characterised from real data: a Keplerian fit to radial-velocity data and a transit fit to a TESS light curve give mass, radius and density, and an interior model of iron, rock, water and gas places the planet on the mass-radius diagram.

**Chapters.** Part I The Solar System. 1 An inventory: what is in the Solar System, and what does it tell about its birth? Masses, orbits, compositions and ages. 2 Formation: how does a disk of dust make planets? The minimum-mass nebula, dust growth, planetesimals and the core-accretion model. 3 Dynamics: why are there gaps in the asteroid belt? Resonances, migration and the stability of planetary systems (M9 holds the methods). 4 Interiors: what is inside a planet? Equations of state, differentiation and the mass-radius relation. 5 Atmospheres: what sets a planet's temperature? Equilibrium temperature, albedo, the greenhouse effect and escape. 6 Surfaces and impacts: what shapes a planet's face? Cratering, volcanism and the planetary defence test of DART. 7 Giant planets and moons: why does Io melt? Tides, tidal heating and subsurface oceans. 8 Small bodies: what do comets and asteroids keep from the beginning? Composition, sample returns and interstellar visitors. Part II Exoplanets. 9 Radial velocities: how do you weigh a planet you cannot see? Keplerian fits, stellar activity and the limits of precision. 10 Transits: how do you measure a planet's size from a dip of light? Light-curve shapes, limb darkening and transit timing. 11 Other methods: what can lenses and cameras see? Microlensing, direct imaging and astrometry with Gaia. 12 Demographics: what is a typical planet? Occurrence rates, the radius valley and the hot-Jupiter puzzle. 13 Habitable zones, first look: where could liquid water exist? Simple climate limits (A17 goes further).

**Experiments.** A club experiment: the transit of a hot Jupiter observed with a small telescope and a CMOS camera, reduced with the photometry of A4. Real data: the NASA Exoplanet Archive, which passed 6,000 confirmed planets on 17 September 2025; Kepler and TESS light curves from MAST; public radial velocities of 51 Pegasi b and other systems from published tables; JPL Horizons ephemerides and the Minor Planet Center; Gaia DR4 (2 December 2026) epoch astrometry and its exoplanet candidates; data on the interstellar objects 1I/ʻOumuamua (2017) and 3I/ATLAS (discovered on 1 July 2025).

**Simulations.** `rvfit`: fits Keplerian orbits to radial velocities; check: recovers the 4.23-day period of 51 Pegasi b and injected orbits in mock data. `transitfit`: transit light curves with limb darkening; check: the depth and duration against the analytic formulas. `interior`: integrates the structure of a planet with layered equations of state; check: an Earth-mass model with an iron core and a rock mantle gives Earth's radius within a few percent. `nbodyss`: a symplectic integrator for planetary systems; check: energy conservation over a million orbits and the Kirkwood gaps in a test-particle belt. `diskgrowth`: dust growth and drift in a disk; check: the drift time scale against the analytic estimate.

**Recent research.** The Kepler mission found the radius valley between super-Earths and sub-Neptunes (Fulton et al., 2017). The TRAPPIST-1 system of seven Earth-size planets was reported in 2017. NASA's DART spacecraft hit the moonlet Dimorphos on 26 September 2022 and shortened its orbit by about 32 minutes. The NASA Exoplanet Archive passed 6,000 confirmed planets in September 2025. The third interstellar object, 3I/ATLAS, was found by the ATLAS survey on 1 July 2025. Gaia DR4 (December 2026) adds astrometric planet candidates, and ESA plans to launch the PLATO mission in 2027. Open problems: the origin of the radius valley, the formation of close-in giants, the frequency of Earth-like planets around Sun-like stars, and stellar activity as a limit on radial velocities.

**Sources.** de Pater and Lissauer, *Planetary Sciences* (2nd edition, 2010); Perryman, *The Exoplanet Handbook* (2nd edition, 2018); Murray and Dermott, *Solar System Dynamics* (1999).

**Lean.** Physlib has orbital mechanics (`Physlib/ClassicalMechanics/OrbitalMechanics`, with the vis-viva equation) and, in `PhyslibAlpha/ClassicalMechanics/OrbitalMechanics`, Kepler's laws and Hohmann transfers, which Lean boxes cite for the Keplerian orbit of chapter 9. The transit geometry is checked in Lean as plane geometry. Interiors, atmospheres and formation models have little support, because they rest on equations of state and on numerical models. Units are checked as in ../43-lean.md.

**Links.** Uses math3:C43 Celestial Mechanics and math3:P2 Statistics. Opens A17 Exoplanet Atmospheres and Habitability.

## Research

### A10 The Early Universe

```yaml
code: A10
title: The Early Universe
slug: the-early-universe
shelf: A
level: research
prereqs: [A8, H4]
math3: []
pages: 450
physh: ["Gravitation, Cosmology & Astrophysics", "Particles & Fields"]
status: planned
state: 2026-12
```

**Why read it.** The first second of the universe is a particle physics experiment that no collider can repeat. You learn how inflation, baryogenesis, phase transitions and nucleosynthesis leave marks that can still be measured, and you test the models against the data of 2025 and 2026.

**Milestone.** The primordial power spectrum derived from quantum fluctuations during slow-roll inflation, with the predictions for the spectral index ns and the tensor-to-scalar ratio r compared with the Planck, ACT DR6 and BICEP/Keck bounds; and a nucleosynthesis network whose abundances are compared with measured deuterium and helium.

**Chapters.** 1 The problems of the hot Big Bang: why is the universe so uniform? Horizon, flatness and relics. 2 Inflation: how does a scalar field drive accelerated expansion? Slow roll, the number of e-folds and the end of inflation. 3 Quantum fluctuations: where do galaxies come from? The Mukhanov-Sasaki equation and the power spectra of scalar and tensor modes. 4 Testing inflation: which models survive? ns, r, running and non-Gaussianity against data. 5 Reheating: how does the inflaton become hot matter? Perturbative decay and preheating. 6 Baryogenesis: why is there more matter than antimatter? The Sakharov conditions, electroweak baryogenesis and leptogenesis. 7 Phase transitions: did the universe boil? The electroweak and QCD transitions, bubbles and topological defects. 8 Dark matter production: how was dark matter made? Freeze-out, freeze-in and non-thermal production. 9 Neutrinos in the early universe: how many light species were there? Neutrino decoupling and N_eff. 10 Nucleosynthesis at precision: does the theory fit? Deuterium, helium and the lithium problem. 11 Primordial gravitational waves: what can still be heard from inflation and phase transitions? Spectra and the bands of pulsar timing arrays and interferometers. 12 Cosmic dawn: what does the 21 cm line say about the first stars? The global signal and its claims. 13 Beyond inflation: what are the alternatives? Bouncing models and their tests.

**Experiments.** Real data: Planck power spectra and likelihoods (Planck Legacy Archive); ACT DR6 spectra on NASA's LAMBDA archive; the BICEP/Keck BK18 likelihood; the NANOGrav 15-year data set (public); primordial deuterium measurements in quasar absorption systems and helium from metal-poor galaxies, as summarised by the PDG; the published global 21 cm spectra of EDGES (2018) and SARAS 3 (2022).

**Simulations.** `slowroll`: integrates the inflaton and the background for any potential; check: ns and r for quadratic and Starobinsky potentials against the slow-roll formulas. `mukhanov`: solves the mode equation; check: the scale-invariant spectrum in exact de Sitter space and the slow-roll tilt. `freezeout`: solves the Boltzmann equation for a relic; check: Ωh² near 0.1 for ⟨σv⟩ near 3 × 10⁻²⁶ cm³/s. `bbnnet`: a nuclear network with measured rates; check: helium and deuterium against the published values for the Planck baryon density. `gwspectrum`: spectra of gravitational waves from a first-order transition; check: the published scaling with transition strength and duration.

**Recent research.** BICEP/Keck set r < 0.036 at 95 percent confidence (2021). ACT DR6 (Louis et al., 2025) measured ns = 0.974 ± 0.003 when combined with Planck, lensing and BAO, higher than Planck alone, which shifts the inflationary models that fit best. On 29 June 2023 NANOGrav, EPTA with InPTA, PPTA and CPTA reported evidence for a nanohertz gravitational-wave background with the Hellings-Downs correlation; supermassive black-hole binaries are the most likely source, and cosmological sources are still tested. EDGES (2018) reported a deep 21 cm absorption trough, and SARAS 3 (2022) did not confirm it. The lithium problem persists. US support for CMB-S4 ended in July 2025, and the Simons Observatory has observed since 2024. Open problems: the energy scale of inflation, the origin of the matter-antimatter asymmetry and a measurement of the cosmic dawn signal.

**Sources.** Kolb and Turner, *The Early Universe* (1990); Mukhanov, *Physical Foundations of Cosmology* (2005); Baumann, *Cosmology* (2022); Lyth and Liddle, *The Primordial Density Perturbation* (2009).

**Lean.** Physlib's FLRW folder has de Sitter space, power-law and radiation-dominated solutions (`Physlib/Cosmology/FLRW/DeSitter.lean`, `SpecificCases`), which Lean boxes cite for the background during and after inflation. Mathlib's ODE theory gives existence of mode solutions. The quantisation of fields in curved spacetime, baryogenesis and phase transitions have little support, because Mathlib and Physlib do not yet have quantum field theory on a curved background. Units are checked as in ../43-lean.md.

**Links.** Uses math3:C16 Quantum Field Theory and math3:N4 Ordinary Differential Equations. It opens no volume in the catalogue; it connects to R6 Quantum Fields in Curved Spacetime, H12 Beyond the Standard Model and R5 Gravitational Waves.

### A11 The Cosmic Microwave Background

```yaml
code: A11
title: The Cosmic Microwave Background
slug: the-cosmic-microwave-background
shelf: A
level: research
prereqs: [A8, F6]
math3: [math3:N13]
pages: 400
physh: ["Gravitation, Cosmology & Astrophysics"]
status: planned
state: 2026-12
```

**Why read it.** The oldest light in the universe is a map of the cosmos when it was 380,000 years old. You learn to go from raw sky maps to the power spectrum and the parameters of the universe, with the same steps that the Planck, ACT and SPT teams take.

**Milestone.** The Planck temperature power spectrum reproduced from the public maps: masking, a pseudo-Cℓ estimator with its mode-coupling correction, beam and noise corrections, and a fit of the six ΛCDM parameters; then a lensing reconstruction and a B-mode bound on simulated maps.

**Chapters.** 1 Discovery and spectrum: how do you know it is a blackbody? Penzias and Wilson, COBE FIRAS and the temperature 2.7255 K. 2 The dipole and the sphere: how do you describe a pattern on the sky? Spherical harmonics, HEALPix pixels and the angular power spectrum. 3 Physics of the peaks: why do the peaks sit where they do? Acoustic oscillations, damping and the dependence on parameters. 4 Polarisation: why is the CMB polarised? Thomson scattering, E and B modes and reionisation. 5 Foregrounds: how do you remove the galaxy? Dust, synchrotron and component separation. 6 Estimating the power spectrum: how do you measure Cℓ on a cut sky? Pseudo-Cℓ, the mode-coupling matrix, noise bias and cosmic variance. 7 Likelihoods: how do you turn Cℓ into parameters? Exact and approximate likelihoods and their tests. 8 Lensing: how does matter bend the CMB? Lensing of the spectra and the quadratic estimator. 9 Secondary effects: what happens to CMB photons on the way? The Sunyaev-Zeldovich effects and the integrated Sachs-Wolfe effect. 10 B modes: can gravitational waves from inflation be seen? Lensing B modes, delensing and the bound on r. 11 Spectral distortions: is the spectrum exactly Planckian? μ and y distortions and the FIRAS limits. 12 Anomalies and tensions: are there surprises? Large-angle anomalies, the lensing amplitude and the Hubble tension. 13 The next experiments: what will ground and space surveys add? The Simons Observatory, SPT-3G and plans after CMB-S4.

**Experiments.** Real data: Planck maps, masks, beams and likelihoods from the Planck Legacy Archive; COBE FIRAS and WMAP data from NASA's LAMBDA archive; ACT DR6 maps and spectra (LAMBDA); published SPT-3G spectra; the BICEP/Keck data products. The reader computes the power spectrum from a Planck map, fits the FIRAS spectrum, and runs a lensing reconstruction on simulated skies.

**Simulations.** `healpix`: a Go implementation of HEALPix pixelisation and spherical harmonic transforms; check: equal pixel areas and the round trip of a band-limited map. `skysim`: Gaussian skies from a given spectrum; check: the recovered spectrum is unbiased with cosmic-variance errors. `pseudocl`: masked power-spectrum estimation; check: unbiased spectra on masked simulations. `lensrec`: a flat-sky quadratic lensing estimator; check: recovers the input lensing potential on simulated lensed maps. `firas`: fits the FIRAS spectrum; check: T = 2.7255 K (Fixsen, 2009) and the upper limits on μ and y.

**Recent research.** Planck's final results (2018) remain the reference for the temperature spectrum. ACT DR6 (Louis et al., 2025) gave H₀ = 67.62 ± 0.50 km/s/Mpc combined with Planck, and its polarisation data alone exclude H₀ = 73 at more than 4σ. SPT-3G D1 (Camphuis et al., 2025) gave H₀ = 66.66 ± 0.60 alone; the combined SPT, ACT and Planck analysis (CMB-SPA) gave H₀ = 67.24 ± 0.35, a 2.8σ difference with DESI DR2 under ΛCDM, and limited early dark energy. BICEP/Keck set r < 0.036 (2021). The Simons Observatory began observing in 2024, and its Large Aperture Telescope saw first light on 22 February 2025. The US agencies ended support for CMB-S4 on 9 July 2025. Open problems: a detection of primordial B modes, the reason for the CMB and distance-ladder disagreement on H₀, and the large-angle anomalies.

**Sources.** Dodelson and Schmidt, *Modern Cosmology* (2nd edition, 2020); Durrer, *The Cosmic Microwave Background* (2nd edition, 2020); Hu and Dodelson, *Cosmic Microwave Background Anisotropies* (Annual Review of Astronomy and Astrophysics, 2002).

**Lean.** Little support. Mathlib has Fourier analysis on the circle and on tori (`Mathlib/Analysis/Fourier/AddCircle.lean`) and harmonic functions, but spherical harmonics on the sphere and their addition theorem are not developed far enough for the estimators of the volume, and statistics of random fields on the sphere are absent. Lean boxes check the algebra of the flat-sky estimators and the Planck spectrum (`Physlib/QuantumMechanics/Blackbody/PlancksLaw.lean`). Units are checked as in ../43-lean.md.

**Links.** Uses math3:N13 Harmonic Analysis, math3:P7 Mathematical Statistics and math3:C6 Signal Processing. It opens no volume in the catalogue.

### A12 Large-Scale Structure and Galaxy Surveys

```yaml
code: A12
title: Large-Scale Structure and Galaxy Surveys
slug: large-scale-structure-and-galaxy-surveys
shelf: A
level: research
prereqs: [A8, F6]
math3: [math3:P4]
pages: 420
physh: ["Gravitation, Cosmology & Astrophysics", "Statistical Physics & Thermodynamics"]
status: planned
state: 2026-12
```

**Why read it.** Galaxies lie on a web of walls, filaments and voids, and its statistics carry a ruler set in the early universe. You learn to measure that ruler in a real galaxy catalogue and to model the web with your own simulations, in the years when DESI, Euclid, Rubin and Roman all deliver data.

**Milestone.** The baryon acoustic oscillation feature measured by the reader in a public galaxy catalogue (SDSS BOSS or the public DESI data) with the Landy-Szalay estimator and a Fourier power spectrum, fitted for the distance scale, and compared with the DESI DR2 measurements.

**Chapters.** 1 Mapping the universe: how did redshift surveys grow? From CfA to 2dF, SDSS and DESI. 2 Random fields: how do you describe a random universe? Correlation functions, power spectra and Gaussian fields. 3 Estimators: how do you count pairs without bias? Landy-Szalay, the FKP power spectrum, windows and weights. 4 Baryon acoustic oscillations: why does a ruler appear in the galaxy distribution? Sound waves in the early plasma and their imprint. 5 Redshift-space distortions: why do clusters look stretched? The Kaiser effect, fingers of god and the growth rate fσ₈. 6 Nonlinear growth: when does linear theory fail? Perturbation theory, the Zel'dovich approximation and reconstruction. 7 Halos and bias: how do galaxies trace matter? The halo model and bias. 8 N-body simulations: how do you simulate a universe? Particle-mesh and tree methods and their convergence. 9 Weak lensing: how does matter distort the shapes of galaxies? Shear, convergence, cosmic shear and S₈. 10 Photometric redshifts: how do you get distances without spectra? Template and machine-learning methods and their errors. 11 Covariances and systematics: how sure is a measurement? Mock catalogues, blinding and the role of imaging systematics. 12 The surveys of the 2020s: what do DESI, Euclid, Rubin and Roman measure? Strategies and first results. 13 Combining probes: why join clustering, lensing and the CMB? Cross-correlations and joint analyses.

**Experiments.** Real data: SDSS BOSS and eBOSS large-scale structure catalogues; the DESI public data; the published DESI DR1 and DR2 BAO measurements; KiDS and DES lensing catalogues; Euclid's Q1 release (19 March 2025, 63.1 square degrees) and its DR1 foundation data (12 November 2026); public N-body suites such as the Quijote simulations for covariances.

**Simulations.** `pm`: a particle-mesh N-body code; check: linear growth on large scales and the published power spectrum of a reference run. `zeldovich`: initial conditions and the Zel'dovich approximation; check: the input power spectrum is recovered from the particles. `paircount`: correlation functions with the Landy-Szalay estimator; check: zero correlation for random catalogues, and the known correlation of a mock with a given spectrum. `pk`: FFT power spectra with shot noise and window corrections; check: unbiased spectra on mocks. `baofit`: template fits for the BAO scale; check: recovers the injected scale in mocks.

**Recent research.** Eisenstein et al. (SDSS) and Cole et al. (2dFGRS) detected the BAO feature in 2005. DESI reported BAO from its first year in April 2024 and from DR2, with more than 14 million galaxies and quasars, on 19 March 2025; DESI finished its five-year survey on 16 April 2026, and its DR3 cosmology results are expected in 2027. KiDS-Legacy (Wright et al., 2025) found S₈ in agreement with Planck. Euclid was launched on 1 July 2023 and released its DR1 foundation data on 12 November 2026, without cosmology results yet. Rubin's LSST began on 29 June 2026, and Roman was launched on 30 August 2026. Open problems: modelling of small scales and baryonic effects, photometric redshift errors, and the consistency of growth and expansion.

**Sources.** Peebles, *The Large-Scale Structure of the Universe* (1980); Mo, van den Bosch and White, *Galaxy Formation and Evolution* (2010); Bernardeau, Colombi, Gaztañaga and Scoccimarro, *Large-scale structure of the Universe and cosmological perturbation theory* (Physics Reports, 2002); Weinberg et al., *Observational probes of cosmic acceleration* (Physics Reports, 2013).

**Lean.** Little support. Mathlib has Gaussian measures and the Fourier transform, so Lean boxes check that a Gaussian field is fixed by its power spectrum in finite dimensions and the algebra of the estimators. Random fields on infinite domains, N-body convergence and the perturbation theory of chapter 6 have no formal treatment. Physlib's linear growth (`PhyslibAlpha/Cosmology/FLRW/LinearGrowth.lean`) supports chapter 5. Units are checked as in ../43-lean.md.

**Links.** Uses math3:P4 Stochastic Processes, math3:P7 Mathematical Statistics, math3:N8 Fourier Analysis and math3:C13 Monte Carlo Methods. Opens A14 Dark Energy and the Expansion of the Universe.

### A13 Dark Matter

```yaml
code: A13
title: Dark Matter
slug: dark-matter
shelf: A
level: research
prereqs: [A8, H4]
math3: []
pages: 420
physh: ["Gravitation, Cosmology & Astrophysics", "Particles & Fields"]
status: planned
state: 2026-12
```

**Why read it.** Five sixths of the matter in the universe is of a kind that no laboratory has detected. You learn the evidence, the candidates and the experiments, and you compute a detector's limit yourself, in the years when the largest xenon detectors began to see solar neutrinos, the "neutrino fog" that will limit every later search.

**Milestone.** The rate of WIMP recoils in a xenon detector computed from the standard halo model and nuclear form factors, an exclusion curve built with a profile likelihood that reproduces the shape of the published LZ and XENONnT limits, and the neutrino floor from coherent scattering of ⁸B solar neutrinos.

**Chapters.** 1 The evidence: why do physicists believe in dark matter? Rotation curves, clusters, lensing, the Bullet Cluster and the CMB. 2 Candidates: what could it be? WIMPs, axions, sterile neutrinos, primordial black holes and ultralight fields. 3 Production: how was it made? Freeze-out, freeze-in, misalignment and the relic density. 4 The halo of the Milky Way: how much dark matter passes through a detector? Local density and the velocity distribution. 5 Direct detection: what does a WIMP do in a detector? Recoil spectra, form factors and spin-independent and spin-dependent couplings. 6 Detectors: how do you see a single recoil? Dual-phase xenon time projection chambers, cryogenic crystals and backgrounds. 7 The neutrino fog: when do neutrinos become the background? Coherent elastic neutrino-nucleus scattering (CEvNS) and the discovery limit. 8 Axion searches: how do you detect a field that oscillates? Haloscopes, helioscopes and resonant cavities. 9 Indirect detection: can dark matter annihilation be seen? Gamma rays from dwarf galaxies, the Galactic Centre excess and cosmic-ray antiparticles. 10 Colliders: can a collider make dark matter? Missing-energy searches and their reach. 11 Small-scale structure: does cold dark matter fit small galaxies? The core-cusp and too-big-to-fail problems and the role of baryons. 12 Astrophysical probes: how do lensing, the Lyman-alpha forest and stellar streams limit the mass of the particle? 13 Statistics of searches: how do you claim a limit or a discovery? Profile likelihoods, CLs and the look-elsewhere effect.

**Experiments.** Real data: the public data of XENONnT; the published limits and likelihood information of LZ, XENONnT and PandaX-4T; the COHERENT measurements of CEvNS; Fermi LAT public data of dwarf galaxies; the PDG review of dark matter; the SPARC rotation curves. The reader computes recoil spectra, rebuilds an exclusion curve, and finds the energy region where ⁸B neutrinos mimic a light WIMP.

**Simulations.** `recoil`: computes WIMP and neutrino recoil spectra in xenon; check: the Helm form factor and published spectra for reference masses. `limits`: Poisson and profile-likelihood limits; check: the Feldman-Cousins tables and coverage on toy experiments. `cevns`: coherent scattering of solar neutrinos; check: the cross section grows as the square of the neutron number. `relic`: freeze-out abundance; check: the standard thermal cross section gives the observed density. `haloscope`: the signal power in a cavity search; check: the published scaling with field, volume and quality factor.

**Recent research.** COHERENT made the first measurement of CEvNS (Akimov et al., Science, 2017). In 2024 XENONnT and PandaX-4T reported the first indications of CEvNS from ⁸B solar neutrinos on xenon, at 2.73σ and 2.64σ, the first step into the neutrino fog. LZ published its 4.2 tonne-year WIMP search in 2025 with a spin-independent limit of 2.2 × 10⁻⁴⁸ cm² at 40 GeV, and XENONnT published a 3.1 tonne-year search (Physical Review Letters, 2025) with a minimum of 1.7 × 10⁻⁴⁷ cm² at 30 GeV. On 8 December 2025 LZ reported 417 live days, a first search below 9 GeV, and 4.5σ evidence for ⁸B CEvNS on xenon. ADMX has excluded some axion models over a narrow mass range. No signal of dark matter has been confirmed. Open problems: the nature of the particle, searches below the neutrino fog with directional detectors, and the interpretation of the Galactic Centre excess.

**Sources.** Bertone (editor), *Particle Dark Matter: Observations, Models and Searches* (2010); Bertone and Hooper, *History of dark matter* (Reviews of Modern Physics, 2018); Jungman, Kamionkowski and Griest, *Supersymmetric dark matter* (Physics Reports, 1996); Lewin and Smith, *Review of mathematics, numerical factors, and corrections for dark matter experiments* (Astroparticle Physics, 1996).

**Lean.** Little support. Lean boxes check the kinematics of elastic recoil (the maximum recoil energy and the minimum velocity) and the algebra of the relic abundance estimate. Mathlib's probability library (`Mathlib/Probability/Distributions`) supports the Gaussian and gamma distributions of the likelihood chapter. The particle models and the nuclear form factors have no formal library. Units are checked as in ../43-lean.md.

**Links.** Uses math3:P7 Mathematical Statistics and math3:C16 Quantum Field Theory. Opens X5 The Dark Sector across Physics.

### A14 Dark Energy and the Expansion of the Universe

```yaml
code: A14
title: Dark Energy and the Expansion of the Universe
slug: dark-energy-and-the-expansion-of-the-universe
shelf: A
level: research
prereqs: [A12]
math3: [math3:P7]
pages: 380
physh: ["Gravitation, Cosmology & Astrophysics"]
status: planned
state: 2026-12
```

**Why read it.** Since 1998 astronomers have known that the expansion of the universe speeds up, and since 2024 the largest survey has hinted that the cause may change with time. At the same time, two ways of measuring the expansion rate today disagree. You learn to reproduce both results from public data and to judge them yourself.

**Milestone.** A joint fit of the DESI DR2 BAO distances, a CMB distance prior and a public supernova sample in the w₀wₐCDM model that reproduces the published preference for evolving dark energy and tests how it changes with the supernova calibration; and a distance-ladder fit of H₀ from the public SH0ES data, compared with the CMB value.

**Chapters.** 1 The discovery: why did two teams find acceleration in 1998? Supernova distances and the cosmological constant (Nobel Prize 2011). 2 The cosmological constant problem: why is Λ so small? Vacuum energy and the coincidence problem. 3 Distances: what does each probe measure? Luminosity, angular-diameter and Hubble distances and the sound horizon. 4 Type Ia supernovae: how standard is a standard candle? Light-curve standardisation, host-galaxy effects and calibration. 5 BAO as a ruler: how does a galaxy survey measure expansion? From correlation functions to distances (A12 gives the methods). 6 The CMB as an anchor: what does the CMB fix? Distance priors and the sound horizon. 7 Models of dark energy: what could change with time? The w₀wₐ form, quintessence and the energy conditions. 8 Modified gravity: could gravity be the cause? Scalar-tensor theories, growth tests and the gravitational-wave speed after GW170817. 9 The distance ladder: how is H₀ measured locally? Parallaxes, Cepheids, the tip of the red giant branch, carbon stars (JAGB) and supernovae. 10 The Hubble tension: is it real? The SH0ES, CCHP and H0DN results and the systematics each side checks. 11 Early-universe solutions: can new physics before recombination help? Early dark energy and extra radiation, and their limits. 12 Evolving dark energy in DESI: how strong is the evidence? The DR1 and DR2 results and their dependence on supernova samples. 13 The next decade: what will Euclid, Rubin, Roman and DESI DR3 decide?

**Experiments.** Real data: the published DESI DR1 and DR2 BAO measurements and their covariances; the Pantheon+, Union3 and DES five-year supernova samples, and the DES recalibration of 2025; the public SH0ES data release; the CCHP distance tables; Planck and ACT distance priors; time-delay distances from TDCOSMO. The reader reruns the w₀wₐ fit with each supernova sample and the H₀ fit with and without each rung of the ladder.

**Simulations.** `distances`: computes all cosmological distances for any w(z); check: the Einstein-de Sitter and de Sitter closed forms. `snfit`: fits supernova distance moduli with a nuisance absolute magnitude; check: recovers parameters of mock samples. `ladder`: a joint fit of parallaxes, Cepheids and supernovae; check: reproduces the published SH0ES H₀ from their public data within its error. `mcmc`: samples the w₀wₐ posterior; check: coverage on mocks and the published contours for DESI with CMB. `growthtest`: compares the growth predicted by each model with fσ₈ data; check: ΛCDM reproduces the linear growth of A8.

**Recent research.** DESI's first BAO results (April 2024) preferred evolving dark energy at 2.5σ to 3.9σ, depending on the supernova sample. DESI DR2 (19 March 2025) found a 2.3σ tension between BAO and CMB under ΛCDM and preferred w₀wₐCDM at 3.1σ with the CMB, and at 2.8σ to 4.2σ with supernovae, with w₀ > -1 and wₐ < 0. A recalibration of the DES supernovae (Popovic et al., November 2025) lowered the DES result from 4.2σ to 3.2σ. On H₀, SH0ES with JWST confirmed its Cepheid distances (Riess et al., 2024), and its 2025 analysis gives about 73.2 to 73.5 km/s/Mpc with errors under 1 km/s/Mpc. The CCHP (Freedman et al., 2025) found H₀ = 70.39 ± 1.22 (stat) ± 1.33 (sys) from the tip of the red giant branch. The H0 Distance Network consensus (April 2026) gave H₀ = 73.50 ± 0.81, more than 6σ from Planck. The CMB gives 67.24 ± 0.35 (SPT, ACT and Planck, 2025). DESI's survey ended on 16 April 2026, and DR3 results are expected in 2027. Open problems: whether dark energy evolves, the cause of the Hubble tension, and the calibration of supernovae at the percent level.

**Sources.** Amendola and Tsujikawa, *Dark Energy: Theory and Observations* (2010); Weinberg et al., *Observational probes of cosmic acceleration* (Physics Reports, 2013); Freedman and Madore, *The Hubble Constant* (Annual Review of Astronomy and Astrophysics, 2010).

**Lean.** Physlib supports the background: `Physlib/Cosmology/FLRW` has the distances, density parameters, energy conditions and de Sitter space, and Lean boxes cite them for chapters 3, 6 and 7. The statistics of the fits and the astrophysics of supernovae and Cepheids have little support, because they rest on empirical calibrations. Units are checked as in ../43-lean.md.

**Links.** Uses math3:P7 Mathematical Statistics and math3:C27 Uncertainty Quantification. Opens X9 Open Problems of Physics in 2026.

### A15 Galaxy Formation

```yaml
code: A15
title: Galaxy Formation
slug: galaxy-formation
shelf: A
level: research
prereqs: [A7, A8]
math3: []
pages: 420
physh: ["Gravitation, Cosmology & Astrophysics", "Fluid Dynamics"]
status: planned
state: 2026-12
```

**Why read it.** Dark matter halos form in a way that simple physics predicts, but the galaxies inside them depend on gas, stars and black holes that push back. You learn to build galaxies in a model, and you meet the surprises of JWST: bright galaxies a few hundred million years after the Big Bang and the puzzling "little red dots".

**Milestone.** A semi-analytic model written by the reader, from merger trees through cooling, star formation and feedback, that reproduces the shape of the galaxy stellar mass function and the cosmic star formation history, and that is then confronted with JWST counts of galaxies at redshift above 10.

**Chapters.** 1 Halos: how do dark matter halos form? Spherical collapse, the Press-Schechter mass function and merger trees. 2 Gas cooling: why do galaxies form at the centres of halos? Cooling functions, cold streams and hot halos. 3 Star formation: how fast does gas turn into stars? The Kennicutt-Schmidt law and molecular clouds. 4 Feedback from stars: why are small galaxies so faint? Supernova-driven winds and the efficiency of galaxy formation. 5 Black holes: how do supermassive black holes grow with their hosts? Accretion, scaling relations and AGN feedback. 6 The cosmic star formation history: when were most stars born? The peak near redshift 2 (Madau and Dickinson, 2014). 7 Quenching and morphology: why do galaxies stop forming stars? Mass and environment quenching, discs and spheroids. 8 Chemical evolution: where do galaxies get their metals? One-zone models and the mass-metallicity relation. 9 Reionisation: when did the first galaxies ionise the universe? Ionising photon budgets and the CMB optical depth. 10 The first galaxies: what has JWST found? Spectroscopic redshifts above 14 and the abundance of bright early galaxies. 11 Little red dots: what are these compact red sources? Black holes in dense gas, stellar models and the evidence for each. 12 Hydrodynamical simulations: how do IllustrisTNG and EAGLE make galaxies? Subgrid models and their calibration. 13 Open problems: what still does not fit?

**Experiments.** Real data: the public IllustrisTNG simulation data; SDSS galaxy catalogues for the local mass function; the public JADES data and other JWST deep fields from MAST; Galaxy Zoo morphologies; published star formation histories. The reader builds the stellar mass function at low redshift, compares number counts at high redshift with the model, and measures the colours and sizes of a sample of little red dots.

**Simulations.** `hmf`: halo mass functions; check: the Press-Schechter function puts all mass in halos and agrees with published N-body fits. `mergertree`: extended Press-Schechter merger trees; check: the trees reproduce the mass function at each redshift. `sam`: a semi-analytic galaxy model; check: the shape of the stellar mass function and the peak of the cosmic star formation history. `cooling`: cooling times in halos; check: the transition mass between cold and hot accretion. `reion`: a reionisation model; check: the Thomson optical depth near the Planck value.

**Recent research.** The Mirage or Miracle survey confirmed MoM-z14 at z = 14.44 in May 2025, and ALMA measured z = 14.18 for JADES-GS-z14-0. JWST found compact red sources called little red dots, with broad lines, strong Balmer breaks and almost no X-rays; in 2025 several groups argued that a black hole inside dense gas explains them (Naidu et al., 2025; de Graaff et al., Astronomy and Astrophysics, 2025), and other models with more stars remain in discussion. Open problems: the number of bright galaxies at the highest redshifts, the nature of little red dots, the seeds of supermassive black holes, and the physics of feedback in simulations.

**Sources.** Mo, van den Bosch and White, *Galaxy Formation and Evolution* (2010); Cimatti, Fraternali and Nipoti, *Introduction to Galaxy Formation and Evolution* (2019); Somerville and Davé, *Physical models of galaxy formation in a cosmological framework* (Annual Review of Astronomy and Astrophysics, 2015).

**Lean.** Little support. The volume rests on phenomenological models and numerical simulations, which have no formal statements to prove. Lean boxes check the algebra of spherical collapse (the overdensity of 1.686 at collapse uses the cycloid solution) and the normalisation of the Press-Schechter mass function, and Physlib's FLRW folder supplies the background. Units are checked as in ../43-lean.md.

**Links.** Uses math3:P4 Stochastic Processes and math3:C13 Monte Carlo Methods. It opens no volume in the catalogue.

### A16 Compact Objects and High-Energy Astrophysics

```yaml
code: A16
title: Compact Objects and High-Energy Astrophysics
slug: compact-objects-and-high-energy-astrophysics
shelf: A
level: research
prereqs: [A6, R3, H1]
math3: []
pages: 450
physh: ["Gravitation, Cosmology & Astrophysics", "Nuclear Physics", "Plasma Physics"]
status: planned
state: 2026-12
```

**Why read it.** White dwarfs, neutron stars and black holes are the densest objects there are, and they power the most energetic events. You learn their structure and the physics of matter falling onto them, and you test dense-matter theory with real measurements of neutron stars.

**Milestone.** The Tolman-Oppenheimer-Volkoff equation solved for several equations of state, giving the mass-radius curve of neutron stars, which is confronted with NICER radii and the masses of the heaviest pulsars; and the spectrum of a thin accretion disk fitted to an X-ray binary.

**Chapters.** Part I Compact stars. 1 White dwarfs: how massive can a white dwarf be? The Chandrasekhar limit with relativistic electrons. 2 Neutron stars: what holds up a neutron star? The TOV equation and the maximum mass. 3 Dense matter: what is the equation of state at nuclear density? Nuclear theory, hyperons and quark matter. 4 Pulsars: how do you time a spinning neutron star? Spin-down, magnetic fields, pulsar timing and binary pulsars. 5 Magnetars and fast radio bursts: what do the strongest magnets do? Field decay, flares and links to fast radio bursts. Part II Accretion. 6 Accretion power: how efficient is falling matter? The Eddington luminosity and efficiency. 7 Thin disks: why does a disk glow? Shakura-Sunyaev disks, viscosity and the disk spectrum. 8 X-ray binaries: how do states change? Hot flows, outbursts and black-hole spin measurements. 9 Black holes: how do you see a horizon? Orbits, the innermost stable orbit and shadows. 10 Jets: how do black holes launch jets? Magnetic extraction and relativistic beaming. Part III Explosions and particles. 11 Supernovae and gamma-ray bursts: what are the brightest explosions? Core collapse, collapsars and afterglows. 12 Kilonovae: what shines after a neutron-star merger? Radioactive heating by heavy elements (A18 holds the nucleosynthesis). 13 Cosmic rays and neutrinos: where are the PeVatrons? Acceleration, propagation and high-energy neutrino sources. 14 Gamma-ray astronomy: what do the highest-energy photons tell you? Space and ground observatories and their sources.

**Experiments.** Real data: the ATNF Pulsar Catalogue; NICER data and published mass-radius posteriors; Fermi LAT and GBM data; Chandra and XMM-Newton archives; LIGO, Virgo and KAGRA events from GWOSC; IceCube public data; the Event Horizon Telescope images. The reader fits a pulsar's spin-down, reads mass-radius posteriors to limit the equation of state, and fits a disk spectrum.

**Simulations.** `tov`: integrates the TOV equation; check: the analytic interior Schwarzschild solution for uniform density and Buchdahl's limit 2GM/(Rc²) < 8/9. `pulsartiming`: timing residuals for spin-down and binary orbits; check: injected parameters are recovered. `thindisk`: the thin-disk spectrum; check: the ν^(1/3) slope at middle frequencies and the Wien tail. `raytrace`: geodesics around a Schwarzschild black hole; check: the photon sphere at 3GM/c² and a shadow radius of √27 GM/c². `crdiffuse`: cosmic-ray diffusion in the galaxy; check: the steepening of the spectrum by the escape time.

**Recent research.** NICER measured the radius of the pulsar PSR J0030+0451 (2019), and the pulsar PSR J0740+6620 has a mass near 2.1 solar masses. GW170817 (2017) joined gravitational waves, a short gamma-ray burst and a kilonova. JWST detected tellurium in the kilonova of GRB 230307A (Levan et al., Nature, 2024). The Event Horizon Telescope imaged M87* (2019) and Sgr A* (2022). IceCube found neutrinos from NGC 1068 (2022) and from the Galactic plane (2023), and KM3NeT reported an event of about 220 PeV, KM3-230213A (Nature, 2025). LHAASO found PeV photons from Galactic sources (2021). The LIGO, Virgo and KAGRA event GW250114 (2025) gave a strong test of Hawking's area law. Open problems: the equation of state of dense matter, the mechanism of fast radio bursts, the launching of jets, and the sources of the highest-energy cosmic rays.

**Sources.** Shapiro and Teukolsky, *Black Holes, White Dwarfs, and Neutron Stars* (1983); Frank, King and Raine, *Accretion Power in Astrophysics* (3rd edition, 2002); Longair, *High Energy Astrophysics* (3rd edition, 2011); Lyne and Graham-Smith, *Pulsar Astronomy* (4th edition, 2012).

**Lean.** Physlib has the Schwarzschild metric (`PhyslibAlpha/Relativity/General/Metrics/Spherical/Schwarzschild.lean`) and the interior solution of an incompressible sphere (`PhyslibAlpha/Relativity/General/Schwarzschild/IncompressibleSphere.lean`), which Lean boxes cite for the uniform-density star and Buchdahl's limit. Mathlib's ODE theory gives local solutions of the TOV equation. Accretion physics, magnetospheres and particle acceleration have little support. Units are checked as in ../43-lean.md.

**Links.** Uses math3:C15 General Relativity and math3:N4 Ordinary Differential Equations. Opens X4 Multi-Messenger Astrophysics.

### A17 Exoplanet Atmospheres and Habitability

```yaml
code: A17
title: Exoplanet Atmospheres and Habitability
slug: exoplanet-atmospheres-and-habitability
shelf: A
level: research
prereqs: [A5, A9]
math3: []
pages: 380
physh: ["Gravitation, Cosmology & Astrophysics", "Atomic, Molecular & Optical", "Interdisciplinary Physics"]
status: planned
state: 2026-12
```

**Why read it.** With JWST, astronomers now read the chemistry of the air of planets around other stars. You learn how a spectrum is turned into molecules and temperatures, and you learn the standards of evidence that a claim of life must meet, through a real public debate.

**Milestone.** A one-dimensional atmosphere model and a Bayesian retrieval written by the reader, applied to the public JWST transmission spectrum of WASP-39b to detect carbon dioxide and sulphur dioxide; then the same tools and standards of evidence applied to the claims about K2-18b.

**Chapters.** 1 Transits and eclipses: how does a planet's air show in starlight? Transmission and emission spectra and phase curves. 2 Opacities: which molecules absorb where? Line lists (HITRAN, ExoMol), pressure broadening and collision-induced absorption. 3 Temperature structure: why do some planets have hot upper layers? Radiative-convective equilibrium and thermal inversions. 4 Chemistry: what molecules should be there? Equilibrium chemistry, mixing and photochemistry. 5 Clouds and hazes: why are some spectra flat? Condensates, hazes and their effect on spectra. 6 Retrievals: how do you get abundances from a spectrum? Bayesian inference, nested sampling and model comparison. 7 Hot Jupiters: what has JWST measured? Molecules, winds and day-night contrasts. 8 Sub-Neptunes: are they water worlds or gas dwarfs? Interior and atmosphere degeneracies. 9 Rocky planets: do they keep their air? Escape, the cosmic shoreline and stellar activity. 10 Habitability: where can liquid water exist? Climate limits, the runaway greenhouse and tidal locking. 11 Biosignatures: what gas could mean life? Oxygen, methane, dimethyl sulphide and false positives. 12 Standards of evidence: when is a detection real? The K2-18b debate as a case study. 13 Future missions: what will PLATO, the ELTs and a future habitable worlds observatory add?

**Experiments.** Real data: JWST spectra of WASP-39b, K2-18b and other planets from MAST and the published reductions; the NASA Exoplanet Archive; the HITRAN and ExoMol line lists; the stellar spectra used to correct for starspots. The reader runs a retrieval on WASP-39b, then on the published K2-18b spectra, and computes the Bayes factors and their translation to σ.

**Simulations.** `transmit`: a one-dimensional transmission spectrum model; check: the size of features against 2HRp/Rs² for scale height H. `rce`: radiative-convective equilibrium; check: the analytic grey atmosphere. `photochem`: a small photochemical network; check: steady state and mass conservation. `retrieve`: nested-sampling retrievals; check: injected abundances are recovered with honest errors. `hz`: habitable-zone limits from a one-dimensional climate model; check: the published runaway-greenhouse and maximum-greenhouse limits for the Sun.

**Recent research.** JWST found sulphur dioxide made by photochemistry in WASP-39b (Tsai et al., Nature, 2023), later seen also with MIRI (Powell et al., Nature, 2024). In 2025 Madhusudhan and collaborators reported dimethyl sulphide or dimethyl disulphide in the MIRI spectrum of K2-18b at about 3σ (Astrophysical Journal Letters, 2025). Several reanalyses found the evidence weak or absent: Taylor (2025), Luque et al. (Astronomy and Astrophysics, 2025), Welbanks et al., and an analysis titled "K2-18b Does Not Meet the Standards of Evidence for Life", which confirms methane and favours carbon dioxide. A 2026 review lists the claim as disputed. Open problems: the atmospheres of rocky planets around M dwarfs, the effect of starspots on transmission spectra, and agreed standards for biosignature claims.

**Sources.** Seager, *Exoplanet Atmospheres: Physical Processes* (2010); Pierrehumbert, *Principles of Planetary Climate* (2010); Heng, *Exoplanetary Atmospheres: Theoretical Concepts and Foundations* (2017); Madhusudhan, *Exoplanetary Atmospheres: Key Insights, Challenges, and Prospects* (Annual Review of Astronomy and Astrophysics, 2019).

**Lean.** Little support. Line lists, chemistry and retrievals are numerical and statistical. Lean boxes check the scale-height formula from the ideal gas (`Physlib/Thermodynamics/IdealGas`), the grey-atmosphere solution as a linear ODE, and the relation between Bayes factors and posterior odds. Units are checked as in ../43-lean.md.

**Links.** Uses math3:P7 Mathematical Statistics, math3:C13 Monte Carlo Methods and math3:C27 Uncertainty Quantification. It opens no volume in the catalogue; it connects to B6 Atmosphere, Ocean and Climate Physics.

### A18 Nuclear Astrophysics

```yaml
code: A18
title: Nuclear Astrophysics
slug: nuclear-astrophysics
shelf: A
level: research
prereqs: [A6, H5]
math3: []
pages: 380
physh: ["Nuclear Physics", "Gravitation, Cosmology & Astrophysics"]
status: planned
state: 2026-12
```

**Why read it.** The carbon in your cells, the iron in your blood and the gold in a ring were made in stars and stellar explosions. You learn which nuclear reactions made them, how physicists measure reactions that happen too slowly for a laboratory, and how a neutron-star merger showed where heavy elements form.

**Milestone.** A nuclear reaction network built by the reader from tabulated rates that runs hydrogen burning, an s-process along the valley of stability and an r-process path from measured and modelled nuclear masses, and that is compared with the solar abundance pattern and with the kilonova of GW170817.

**Chapters.** 1 The abundances: what is the universe made of? Solar, meteoritic and stellar abundances and the paper of Burbidge, Burbidge, Fowler and Hoyle (1957). 2 Thermonuclear rates: how fast do nuclei fuse in a star? Cross sections, the S-factor, the Gamow window and resonances. 3 Measuring slow reactions: how do you measure a rate that is almost zero? Underground accelerators (LUNA), inverse kinematics and indirect methods. 4 Hydrogen burning: which reactions power the Sun? The pp chains, the CNO cycles and solar neutrinos. 5 Helium burning: why does carbon exist? The Hoyle state and the 12C(α,γ)16O reaction. 6 Advanced burning: how does a massive star make iron? Carbon, neon, oxygen and silicon burning and nuclear statistical equilibrium. 7 Core-collapse supernovae: what role do neutrinos play? Neutrino transport, SN 1987A and explosive nucleosynthesis. 8 The s-process: how do slow neutron captures make half the heavy elements? Neutron sources and branchings. 9 The r-process: where do rapid neutron captures happen? Waiting points, fission and sites. 10 Kilonovae: what did GW170817 make? Light curves, opacities and the elements seen. 11 Other processes: what makes the rare proton-rich nuclei? The p-process, the νp-process and the i-process. 12 Galactic chemical evolution: how did the galaxy fill with metals? Yields, delays and old stars as fossils. 13 Nuclear data: what will new facilities measure? Masses and decays of exotic nuclei at FRIB and other facilities.

**Experiments.** Real data: the JINA REACLIB rate library; the Atomic Mass Evaluation (AME2020); ENDF and NNDC nuclear data; solar abundances (Asplund and collaborators); the published LUNA measurements; Borexino neutrino fluxes; the published light curves and spectra of the GW170817 kilonova and of GRB 230307A.

**Simulations.** `gamow`: the Gamow peak and the reaction rate for any pair of nuclei; check: the analytic peak energy and width. `network`: a stiff reaction network with an implicit solver; check: the pp chain releases 26.7 MeV per helium and conserves baryon number. `sprocess`: neutron captures in the classical model; check: the product of cross section and abundance is nearly constant along the main path. `rprocess`: a waiting-point r-process; check: abundance peaks near mass 80, 130 and 195. `gce`: a one-zone chemical evolution model; check: the instantaneous recycling solution.

**Recent research.** Borexino detected CNO neutrinos from the Sun (2020). LUNA measured the d(p,γ)³He rate at energies of Big Bang nucleosynthesis (Mossa et al., Nature, 2020). The kilonova of GW170817 (2017) showed that neutron-star mergers make r-process elements, and JWST found tellurium in the kilonova of GRB 230307A (Levan et al., Nature, 2024). The Facility for Rare Isotope Beams (FRIB) began operation in 2022. Open problems: the 12C(α,γ)16O rate, the share of r-process elements from mergers and from rare supernovae, the i-process and the masses of neutron-rich nuclei.

**Sources.** Iliadis, *Nuclear Physics of Stars* (2nd edition, 2015); Rolfs and Rodney, *Cauldrons in the Cosmos* (1988); Clayton, *Principles of Stellar Evolution and Nucleosynthesis* (1968).

**Lean.** Little support. Lean boxes check the Gamow peak by maximising the integrand, the conservation laws of a network as linear invariants, and the steady-state solution of the CNO cycle. Nuclear rates and masses are measured or modelled data with no formal theory in Mathlib or Physlib. Units are checked as in ../43-lean.md.

**Links.** Uses math3:N4 Ordinary Differential Equations and math3:C1 Numerical Analysis. It opens no volume in the catalogue; it connects to H18 Nuclear Structure and Exotic Nuclei.

### A19 The Sun and Space Weather

```yaml
code: A19
title: The Sun and Space Weather
slug: the-sun-and-space-weather
shelf: A
level: research
prereqs: [A6, E11]
math3: []
pages: 380
physh: ["Gravitation, Cosmology & Astrophysics", "Plasma Physics"]
status: planned
state: 2026-12
```

**Why read it.** The Sun is the only star that can be seen in detail, and its storms can damage satellites and power grids. You learn how sound waves reveal the Sun's interior, how its magnetic cycle works, and how forecasters predict when a solar eruption will reach the Earth. E11 holds the solar wind and the plasma physics of space; this volume holds the Sun as a magnetic star and space weather as a forecast.

**Milestone.** The internal rotation of the Sun, with the tachocline, inverted from public helioseismic frequencies; a flux-transport dynamo model that makes a butterfly diagram with an eleven-year cycle; and a forecast of the arrival time of a coronal mass ejection with a drag-based model, checked against observed events of cycle 25.

**Chapters.** 1 The Sun as a star: what is known with certainty? Mass, luminosity, age, composition. 2 The solar interior: how well does the standard model fit? The models of A6 compared with measurements. 3 Helioseismology: how do you hear the inside of the Sun? p-modes, ray paths and the inversion of frequencies. 4 Rotation and the tachocline: why does the Sun's equator spin faster? The rotation profile and its consequences. 5 The solar dynamo: how does the Sun make its magnetic field? Mean-field theory and the Babcock-Leighton mechanism. 6 The sunspot cycle: can the next maximum be predicted? The sunspot record, polar fields as precursors and the forecasts of cycle 25. 7 Magnetic fields at the surface: how do sunspots form? Flux emergence, magnetograms and the photospheric network. 8 The chromosphere and corona: how is the outer atmosphere structured? Loops, open fields and the coronal heating problem (E11 holds the plasma theory). 9 Flares: how is magnetic energy released so fast? Reconnection in flares, particle acceleration and X-ray classes. 10 Coronal mass ejections: how does the Sun throw off a billion tonnes? Initiation, propagation and interaction with the solar wind. 11 Solar energetic particles: why are they a danger to astronauts? Acceleration at shocks and propagation. 12 Space weather at the Earth: what happens when a storm arrives? Geomagnetic storms, induced currents in grids and effects on satellites and navigation. 13 Forecasting: how good are predictions? Models of the solar wind and CMEs, skill scores and operational centres. 14 Missions: what are the new eyes on the Sun? Parker Solar Probe, Solar Orbiter, DKIST, PUNCH and Proba-3.

**Experiments.** Home and club labs: sunspot counts with a projected solar image, shared with other readers and compared with the international sunspot number; the geomagnetic field recorded every minute by a phone magnetometer or an ESP32 with a magnetometer module during a storm, compared with official indices. Real data: the sunspot number from SILSO (Royal Observatory of Belgium); SDO images and magnetograms through JSOC; GONG and SDO/HMI helioseismic data; GOES X-ray fluxes and NOAA Space Weather Prediction Center products; OMNIWeb solar wind data; the Solar Orbiter archive; Parker Solar Probe data through NASA's CDAWeb.

**Simulations.** `cycle`: fits sunspot cycles with a standard shape; check: reproduces the published amplitudes and the timing of cycle 25. `pmodes`: computes p-mode frequencies of a solar model; check: the asymptotic Duvall law and the large separation near 135 μHz. `rotinv`: a regularised inversion for rotation; check: recovers an injected profile from noisy synthetic splittings. `dynamo`: an axisymmetric flux-transport dynamo; check: a butterfly diagram with equatorward migration and a period that scales with the meridional flow speed. `cmedrag`: a drag-based model of CME propagation; check: published transit times of well-observed events.

**Recent research.** Solar cycle 25 reached its maximum in the smoothed sunspot number in October 2024, at about 160.9 (SILSO), higher than the maximum of cycle 24 (116.4), and NASA and NOAA announced the solar maximum period in October 2024. Parker Solar Probe passed 6.1 million km from the solar surface on 24 December 2024 at about 692,000 km/h, and ended its prime mission with perihelion 24 on 19 June 2025. Solar Orbiter took the first images of the Sun's south pole (published 11 June 2025) and saw mixed magnetic polarity there at maximum. PUNCH was launched on 11 March 2025, and Proba-3 released its first images of an artificial eclipse on 16 June 2025. The DKIST solar telescope saw first light in 2020. Open problems: the prediction of cycle amplitudes, the trigger of eruptions, forecasts of the magnetic field inside a CME, and the role of the tachocline in the dynamo.

**Sources.** Stix, *The Sun: An Introduction* (2nd edition, 2002); Aschwanden, *Physics of the Solar Corona* (2005); Christensen-Dalsgaard, *Helioseismology* (Reviews of Modern Physics, 2002); Charbonneau, *Dynamo models of the solar cycle* (Living Reviews in Solar Physics, 2020).

**Lean.** Little support. Physlib's fluid dynamics folder (`Physlib/FluidDynamics`) has the Euler and Navier-Stokes equations, but no magnetohydrodynamics, so the dynamo and the eruptions get written reasons. Lean boxes check the asymptotic p-mode relation from a WKB argument stated as algebra, the linear inverse problem of rotation as a least-squares problem, and the induction equation in one dimension. Units are checked as in ../43-lean.md.

**Links.** Uses math3:C44 Geophysical Fluid Dynamics and math3:N40 Inverse Problems. It opens no volume in the catalogue; it connects to B4 Geophysics for the Earth's magnetic field.

## Coverage

The `physh` fields of shelf A cover eight APS PhySH disciplines. The table gives the volumes at each level; coverage.md has the full table across all shelves.

| PhySH discipline | Undergraduate | Graduate | Research |
| --- | --- | --- | --- |
| Gravitation, Cosmology & Astrophysics | A1, A2, A3 | A4, A5, A6, A7, A8, A9 | A10, A11, A12, A13, A14, A15, A16, A17, A18, A19 |
| Nuclear Physics | A2 | A6 | A16, A18 |
| Atomic, Molecular & Optical | | A4, A5 | A17 |
| Plasma Physics | | A5 | A16, A19 |
| Particles & Fields | | A8 | A10, A13 |
| Fluid Dynamics | | A6, A9 | A15 |
| Statistical Physics & Thermodynamics | | A7 | A12 |
| Nonlinear Dynamics | | A7 | |
| Interdisciplinary Physics | | | A17 |

Gravitation, Cosmology & Astrophysics has its main home here, with six graduate and ten research volumes; shelf R holds the gravitational side of the discipline (R3 to R8) and shelf X the joint fields (X4, X5). Nuclear Physics gets its astrophysical research home in A18, next to the laboratory volumes of shelf H. The other disciplines have their main homes on other shelves, and shelf A adds to them through spectroscopy (Atomic, Molecular & Optical), the plasmas of stars and the Sun (Plasma Physics), early-universe particle physics and dark matter (Particles & Fields), convection and gas dynamics (Fluid Dynamics), self-gravitating systems and random fields (Statistical Physics & Thermodynamics), orbits and chaos in galactic potentials (Nonlinear Dynamics) and astrobiology (Interdisciplinary Physics). The degree core of astrophysics (an IOP or APS degree option in astrophysics) is covered by A1 to A3 at undergraduate level.

## Concept homes

| Concept, law, effect or experiment | Home |
| --- | --- |
| Celestial sphere, coordinates, sidereal time | A1 |
| Eratosthenes' measurement of the Earth, Aristarchus' distances | A1 |
| Kepler's laws from Tycho's data (first treatment) | A1 (Newtonian derivation: M1; perturbations: M9) |
| Magnitude scale, telescope aperture and resolution (first treatment) | A1 |
| Parallax and the parsec | A1 |
| Leavitt's period-luminosity relation, Hubble's 1929 law | A1 |
| Hertzsprung-Russell diagram | A1 |
| Saha equation in stellar atmospheres, the spectral sequence | A2 |
| Hydrostatic equilibrium and virial temperature of a star | A2 |
| Schwarzschild criterion for convection | A2 |
| pp chain and CNO cycle, Gamow peak (first treatment) | A2 (rates and networks: A18) |
| Solar neutrino problem (Homestake, SNO) | A2 (oscillation theory: H8) |
| Lane-Emden equation and polytropes | A2 |
| Chandrasekhar mass (first treatment) | A2 (relativistic treatment: A16) |
| Rotation curves and the case for dark matter in galaxies | A3 |
| Tully-Fisher and Faber-Jackson relations | A3 |
| Friedmann equations and the FLRW model (first treatment) | A3 (full theory: A8) |
| Accelerating expansion from supernovae (1998) | A3 (dark energy models and tests: A14) |
| CCD equation, signal-to-noise ratio, photometric calibration | A4 |
| Seeing, Fried parameter, adaptive optics | A4 |
| Aperture synthesis, van Cittert-Zernike theorem, VLBI | A4 |
| Lomb-Scargle periodogram | A4 |
| Radiative transfer equation, Eddington approximation, limb darkening | A5 |
| Bremsstrahlung, synchrotron emission of power-law electrons and inverse Compton scattering as astrophysical spectra | A5 (single-particle synchrotron spectrum: E5) |
| Sunyaev-Zeldovich effect (as a radiative process) | A5 (as a cosmological probe: A11) |
| Dispersion measure, Faraday rotation measure | A5 |
| Voigt profile, curve of growth, 21 cm hyperfine line | A5 |
| Henyey method, mixing-length theory | A6 |
| Standard solar model, solar abundance problem | A6 |
| White-dwarf cooling and crystallisation | A6 |
| Asteroseismology, large and small separations | A6 (helioseismic inversion: A19) |
| Collisionless Boltzmann equation, Jeans equations, Jeans theorem | A7 |
| Toomre stability criterion, density-wave theory of spirals | A7 |
| Dynamical friction | A7 |
| Gaia-Enceladus, the Gaia phase spiral | A7 |
| NFW profile, core-cusp problem | A7 (small-scale problems as a dark matter test: A13) |
| Big Bang nucleosynthesis | A8 (precision tests and the lithium problem: A10) |
| Recombination, Peebles three-level atom | A8 |
| Cosmological perturbation theory, Boltzmann hierarchy | A8 |
| Baryon acoustic oscillations (theory) | A8 (measurement: A12) |
| Radial-velocity and transit methods | A9 |
| Planetary interiors and the mass-radius relation | A9 |
| Radius valley | A9 |
| Inflation, Mukhanov-Sasaki equation, primordial power spectra | A10 (first treatment: A8) |
| Baryogenesis and the Sakharov conditions | A10 |
| N_eff and neutrino decoupling | A10 |
| Global 21 cm signal (EDGES, SARAS 3) | A10 |
| CMB power spectrum estimation, HEALPix, CMB lensing | A11 |
| CMB polarisation, E and B modes, spectral distortions | A11 |
| Galaxy correlation function, Landy-Szalay estimator | A12 |
| Redshift-space distortions, galaxy bias, halo model | A12 |
| Cosmic shear and S₈ | A12 |
| WIMP direct detection, standard halo model | A13 |
| Neutrino fog, CEvNS as a background | A13 (CEvNS as neutrino physics: H8) |
| Axion haloscopes | A13 |
| Cosmological constant problem | A14 |
| Hubble tension and the distance ladder (Cepheids, TRGB, JAGB) | A14 |
| w₀wₐ parameterisation, DESI evolving-dark-energy hint | A14 |
| Press-Schechter mass function, merger trees | A15 |
| Kennicutt-Schmidt law, stellar and AGN feedback | A15 |
| Cosmic star formation history | A15 |
| Little red dots | A15 |
| Tolman-Oppenheimer-Volkoff equation, neutron-star mass-radius relation | A16 |
| Eddington luminosity, Shakura-Sunyaev disk | A16 |
| Pulsar timing (single pulsars and binaries) | A16 (pulsar timing arrays: R5) |
| Kilonova light curves | A16 (r-process nucleosynthesis: A18) |
| Transmission spectroscopy and atmospheric retrieval | A17 |
| Habitable zone, runaway greenhouse | A17 |
| Biosignatures and standards of evidence | A17 |
| S-factor, LUNA, nuclear reaction networks | A18 |
| s-process and r-process | A18 |
| Helioseismic inversion, tachocline | A19 |
| Solar dynamo, Babcock-Leighton mechanism, butterfly diagram | A19 |
| Flares and coronal mass ejections, space weather forecasting | A19 |

Concepts recalled on this shelf with their homes elsewhere: Newton's law of gravity (M1), celestial mechanics and resonances (M9), Planck's law and the blackbody (Q1), the Doppler effect (M2 for sound, R1 for light), special relativity (R1), the Schwarzschild metric and black holes (R3, R4), gravitational waves and pulsar timing arrays (R5), neutrino oscillations (H8), the solar wind, coronal heating and magnetic reconnection (E11), radiation of accelerated charges (E4), the Boltzmann equation (T3), and multi-messenger astronomy (X4).

## Proposed changes

Applied to the catalogue on 2026-12-17: items 1 and 4. The other items need no change.

1. **Math 3.0 prerequisites for shelf A.** The catalogue gives no `math3` field to any volume of shelf A, so the YAML blocks above carry `math3: []`, while the Links paragraphs name the Math 3.0 volumes that each volume uses. Proposal: add direct `math3` prerequisites where a volume needs a Math 3.0 volume that its physics prerequisites do not give: A1 [math3:N1], A8 [math3:C15], A11 [math3:N13], A12 [math3:P4] and A14 [math3:P7]. The others are covered by the closure of their physics prerequisites (F3, F4 and F6).
2. **Split between A19 and E11.** E11 (which needs A3) holds the solar wind, coronal heating, reconnection and magnetospheres; A19 (which needs E11) holds the solar interior, helioseismology, the dynamo, eruptions and space weather forecasting. This plan keeps that split in the concept homes. No change to the catalogue.
3. **Split between A16, R4, R5 and X4.** A16 holds compact stars, accretion, pulsars and high-energy sources; R4 holds black-hole theory, R5 gravitational waves and pulsar timing arrays, and X4 their joint analysis. No change to the catalogue; the concept homes above follow this split.
4. **F6 for the graduate data volumes.** A7 and A9 analyse Gaia and TESS data at scale, and F6 Data Analysis for Physicists is not in the closure of their prerequisites (A2 and A3 do not need it). Proposal: A7 prereqs [A3, M3, F6] and A9 prereqs [A2, M5, F6]. F6 is undergraduate (year 2), so the level rule holds.
5. **No year-2 astronomy volume.** A reader who takes A1 in year 1 waits until year 3 for A2. This is acceptable, since A2 needs T1 and Q1, and A1 already opens A4 for graduate readers; no change.
