# Shelf R: Relativity and gravitation

Shelf R holds the physics of space, time and gravity: special relativity, general relativity, black holes, gravitational waves, quantum fields in curved spacetime, numerical relativity and the experimental tests of gravity. It starts in year 2 with R1 Special Relativity, which a reader meets through muons from cosmic rays, particle masses in open collider data and the clocks of satellite navigation. R2 Gravitation: A First Course in General Relativity in year 4 reaches the Schwarzschild solution, the classical tests and the quadrupole formula with the least mathematics that can carry them. R3 General Relativity is the graduate volume: the full theory on manifolds, the Kerr solution and the singularity theorems. Five research volumes end the shelf: R4 Black Holes, R5 Gravitational Waves, R6 Quantum Fields in Curved Spacetime, R7 Numerical Relativity and R8 Testing Gravity. Their state in December 2026 includes the fourth observing run of LIGO, Virgo and KAGRA (May 2023 to November 2025) with the GWTC-4.0 and GWTC-5.0 catalogues, the Event Horizon Telescope images of M87* and Sgr A*, the evidence from pulsar timing arrays for a gravitational-wave background (June 2023), and the adoption of LISA by ESA (January 2024). The shelf takes its electromagnetism from E1, its mechanics from M3, its geometry from F9 and Math 3.0 (math3:G4, math3:G8, math3:C15), and its field theory from H2 and H3. R1 opens E4, H1 and A3; R2 opens F13; R3 opens H17, A8 and A16; R5 opens X4; R6 opens X1. The Lean parts tie to Mathlib and to Physlib (formerly PhysLean; github.com/leanprover-community/physlib, on Lean v4.36.0), whose folders `Physlib/Relativity` (Lorentz group, SL(2,C), tensors, special relativity, causality, speed of light, an early general-relativity part) and `Physlib/Cosmology` (FLRW) this shelf uses.

## Summary

| Code | Title | Level | Year | Pages | Milestone |
| --- | --- | --- | --- | --- | --- |
| R1 | Special Relativity | undergraduate | 2 | 300 | Lorentz transformations and E = mc², tested on muons and collider data |
| R2 | Gravitation: A First Course in General Relativity | undergraduate | 4 | 450 | The Schwarzschild geometry and the four classical tests, with GPS |
| R3 | General Relativity | graduate | | 550 | Einstein's equations, the Kerr solution and the singularity theorems |
| R4 | Black Holes | research | | 450 | Black hole mechanics, quasinormal modes and the shadow, against EHT and LVK data |
| R5 | Gravitational Waves | research | | 450 | A binary merger found by matched filtering in open LIGO data |
| R6 | Quantum Fields in Curved Spacetime | research | | 420 | The Hawking and Unruh effects, and the Page curve |
| R7 | Numerical Relativity | research | | 400 | A binary black hole evolved in 3+1 form and compared with SXS waveforms |
| R8 | Testing Gravity | research | | 400 | The PPN framework and the bounds of December 2026 on deviations from GR |

Totals: 8 volumes, 3,420 pages. Undergraduate: 2 volumes, 750 pages (year 2: 1 volume, 300 pages; year 4: 1 volume, 450 pages). Graduate: 1 volume, 550 pages. Research: 5 volumes, 2,120 pages.

## Undergraduate

### R1 Special Relativity

```yaml
code: R1
title: Special Relativity
slug: special-relativity
shelf: R
level: undergraduate
year: 2
prereqs: [E1]
math3: []
pages: 300
physh: ["General Physics"]
status: planned
```

**Why read it.** Muons made high in the atmosphere live only about two microseconds, yet they reach the ground. Your phone finds its position only because the clocks of navigation satellites are corrected for relativity. In this volume you learn why: from two principles you derive time dilation, length contraction and E = mc², and you test each one on real data, from cosmic-ray muons to the masses of particles in open collider data.

**Milestone.** The Lorentz transformations derived from the relativity principle and the constancy of the speed of light, with their consequences (time dilation, length contraction, the relativity of simultaneity, the energy-momentum relation E² = (pc)² + (mc²)²), each tested on a measurement: muon survival, the invariant mass of particles in CERN Open Data, and the relativistic Doppler shift.

**Chapters.** 1 The problem: why did light not fit Newton's mechanics? Galilean relativity, Maxwell's equations from E1, the Michelson-Morley experiment. 2 Einstein's two postulates: what follows from a constant speed of light? Clocks, simultaneity and the light clock. 3 Time dilation and length contraction: why do fast muons live longer? The muon experiments of Rossi and Hall and of Frisch and Smith. 4 The Lorentz transformation: how do coordinates change between frames? Derivation, rapidity, velocity addition. 5 Spacetime diagrams: how do you draw relativity? Minkowski diagrams, light cones, causality. 6 The twin paradox: who ages less, and why? Proper time along world lines, the Hafele-Keating clocks. 7 Four-vectors: what quantities all observers agree on? The interval, four-velocity and four-momentum. 8 Energy and momentum: where does E = mc² come from? Relativistic energy, mass in nuclear and particle reactions. 9 Collisions and decays: how do physicists find new particles? Invariant mass, thresholds, Compton scattering. 10 Light and Doppler: why does a source moving across your line of sight change colour? The relativistic Doppler effect and aberration, Ives-Stilwell. 11 Electromagnetism and relativity: why is magnetism a relativistic effect? The field of a moving charge (full covariant form in E4). 12 Towards gravity: why does an accelerated frame look like gravity? The equivalence principle and the step to R2.

**Experiments.** Home labs: a CosmicWatch muon detector (an open design from MIT with a plastic scintillator, a silicon photomultiplier and an Arduino, about the cost of a phone) to count muons at the ground floor and on a high floor or a mountain, and to compare the rate with the prediction with and without time dilation; the speed of light from the microwave oven experiment of E4; the time delay of light over a long cable timed with a microcontroller. Real data: the Michelson-Morley 1887 table; the muon lifetime data of Frisch and Smith (1963); the muon g-2 storage ring lifetimes at CERN (Bailey et al., Nature, 1977), which show time dilation at γ ≈ 29; Bertozzi's 1964 measurement of the speed of fast electrons; dimuon events from CERN Open Data (CMS or LHCb education data sets), from which the reader computes invariant masses and finds the J/ψ, Υ and Z peaks; particle masses from the Particle Data Group; nuclear masses from the AME atomic mass evaluation to compute binding energies.

**Simulations.** `lorentz`: transforms events between frames and draws Minkowski diagrams; check: the interval is invariant to rounding error. `muons`: the survival of muons from the upper atmosphere; check: the survival fraction with time dilation against the measured rates. `twins`: integrates proper time along any world line; check: the twin result for a round trip and the Hafele-Keating predicted shifts. `invmass`: computes invariant masses from four-vectors in an open data file; check: the Z peak near 91.19 GeV and the J/ψ near 3.097 GeV against the PDG. `doppler`: the relativistic Doppler shift and aberration; check: the transverse Doppler factor 1/γ.

**Sources.** Taylor and Wheeler, *Spacetime Physics* (2nd edition, 1992); French, *Special Relativity* (1968); Rindler, *Introduction to Special Relativity* (2nd edition, 1991); Morin, *Special Relativity for the Enthusiastic Beginner* (2017).

**Lean.** Physlib has the Lorentz group, the Minkowski matrix, the speed of light and special-relativity files on proper time and the twin paradox (`Physlib/Relativity/Special`, `Physlib/Relativity/LorentzGroup`, `Physlib/Relativity/SpeedOfLight`), so Lean boxes check that boosts preserve the interval, that boosts compose by adding rapidities, and the proper time of the twins. Mathlib's linear algebra checks the derivation of the Lorentz transformation from linearity and the invariance of the light cone. Units of every displayed equation are checked with ../43-lean.md.

**Links.** Math 3.0: math3:A1 (linear algebra), math3:N1 (calculus for proper time). Opens: E4 Electrodynamics, R2, H1 Nuclear and Particle Physics and A3 Galaxies and Cosmology.

### R2 Gravitation: A First Course in General Relativity

```yaml
code: R2
title: "Gravitation: A First Course in General Relativity"
slug: gravitation-a-first-course-in-general-relativity
shelf: R
level: undergraduate
year: 4
prereqs: [R1, M3]
math3: []
pages: 450
physh: ["Gravitation, Cosmology & Astrophysics"]
status: planned
```

**Why read it.** Gravity is not a force in Einstein's theory but the shape of spacetime. This volume gets you to the physics as early as possible: you compute orbits and light paths in the geometry around a star, you see why GPS clocks must be corrected by 38 microseconds a day, and you find gravitational waves in open data from LIGO.

**Milestone.** The Schwarzschild geometry and its four classical tests (the perihelion of Mercury, the bending of light, the gravitational redshift and the Shapiro delay), the GPS clock correction, and the quadrupole formula, checked against the orbital decay of the Hulse-Taylor pulsar.

**Chapters.** Part I Geometry as gravity. 1 The equivalence principle: why do all bodies fall alike? Eötvös experiments and freely falling frames. 2 Gravity as geometry: what is curved spacetime? Metrics, line elements and geodesics in simple cases. 3 The gravitational redshift: do clocks tick slower downstairs? Pound-Rebka, Gravity Probe A, and GPS. Part II The Schwarzschild geometry. 4 The Schwarzschild metric: what is the geometry outside a star? The metric, its symmetries, conserved quantities. 5 Orbits: why does Mercury's orbit precess? Effective potential, perihelion shift, the innermost stable circular orbit. 6 Light: how much does the Sun bend starlight? Light deflection, the 1919 eclipse, gravitational lensing, the Shapiro delay. 7 Black holes: what happens at r = 2GM/c²? The horizon, infalling observers, Eddington-Finkelstein coordinates. Part III Field equations and waves. 8 Tensors and curvature: how do you measure curvature? Vectors, covariant derivatives and the Riemann tensor, the minimum for the field equations. 9 Einstein's equation: what makes spacetime curve? The stress-energy tensor and the field equations, the Newtonian limit. 10 Gravitational waves: how does a ripple of spacetime travel? Linearized gravity, polarizations, effects on test masses. 11 Sources of waves: how much does a binary radiate? The quadrupole formula and the Hulse-Taylor pulsar. 12 Detecting waves: how did LIGO see a merger? Interferometers, the chirp, GW150914. 13 Cosmology: how does the universe expand? The FLRW metric and the Friedmann equation (full cosmology in A3 and A8). 14 Rotating black holes: what does spin add? The Kerr metric in outline, frame dragging, the EHT images.

**Experiments.** Home and real data: Android phones can log raw GNSS measurements with Google's GnssLogger app, and the reader uses them with broadcast ephemerides (NASA CDDIS) to find the satellite clock correction and its relativistic parts; the perihelion of Mercury from JPL Horizons ephemerides, with the Newtonian and the relativistic parts separated; the 1919 eclipse plates as published by Dyson, Eddington and Davidson, re-analysed; the Shapiro delay measured by Cassini (Bertotti, Iess and Tortora, Nature, 2003); the orbital decay of PSR B1913+16 (Weisberg and Huang, Astrophysical Journal, 2016) and pulsar parameters from the ATNF pulsar catalogue; the GW150914 strain data from the Gravitational Wave Open Science Center (GWOSC), filtered to show the chirp; the Event Horizon Telescope images of M87* (2019) and Sgr A* (2022), with the ring size compared with the shadow of a Schwarzschild black hole.

**Simulations.** `geodesic`: integrates timelike and null geodesics in Schwarzschild; check: conserved energy and angular momentum, the ISCO at 6GM/c², and the perihelion shift 6πGM/(c²a(1 - e²)) per orbit in the weak field. `deflection`: light bending; check: 1.75 arcseconds at the solar limb. `gps`: computes the clock rate of a GPS satellite; check: about +45.7 μs a day from gravity and -7.2 μs a day from motion, net about +38.5 μs. `shapiro`: the delay for a signal grazing the Sun; check: the Cassini geometry. `binary`: evolves a binary under quadrupole radiation reaction; check: the period decay of PSR B1913+16 against the measured value. `chirp`: a Newtonian chirp template and a simple matched filter; check: it finds GW150914 in GWOSC data near the published chirp mass.

**Sources.** Hartle, *Gravity: An Introduction to Einstein's General Relativity* (2003); Schutz, *A First Course in General Relativity* (2nd edition, 2009); Taylor, Wheeler and Bertschinger, *Exploring Black Holes* (2nd edition, online draft); Moore, *A General Relativity Workbook* (2013).

**Lean.** Lean boxes check the conserved quantities of Schwarzschild geodesics, the effective-potential analysis and the ISCO at 6GM/c², the weak-field perihelion shift and light deflection as limits, and the GPS clock rate. These are computations in coordinates that Mathlib's calculus supports. Mathlib has smooth manifolds but not the Riemann curvature tensor or the Einstein equation, and Physlib's general-relativity part is at an early stage, so the field equations are stated in coordinates with written reasons. Physlib's FLRW folder supports the cosmology chapter. Units of every displayed equation are checked.

**Links.** Math 3.0: math3:N4 (ODE for geodesics), math3:G3 (curves and surfaces as a model of curvature), math3:C15 (general relativity, the mathematical treatment). Opens: F13 Philosophy of Physics and R3.

## Graduate

### R3 General Relativity

```yaml
code: R3
title: General Relativity
slug: general-relativity
shelf: R
level: graduate
prereqs: [R2, F9]
math3: [math3:G8]
pages: 550
physh: ["Gravitation, Cosmology & Astrophysics"]
status: planned
state: 2026-12
```

**Why read it.** This is the general relativity of a working researcher. You learn the theory on manifolds, with no special coordinates: the field equations from an action, the global structure of spacetimes, the Kerr solution for spinning black holes and the singularity theorems of Penrose and Hawking. It prepares you for every research volume of the shelf, and it ends with the proofs of black-hole stability completed since 2018.

**Milestone.** Einstein's equations derived from the Einstein-Hilbert action, the Kerr solution and its properties, and Penrose's 1965 singularity theorem proved from the Raychaudhuri equation and the notion of a trapped surface.

**Chapters.** Part I The theory. 1 Manifolds and tensors: what is a spacetime? Manifolds, tensors, forms (from F9 and math3:G8). 2 Connections and curvature: how do you transport a vector? The Levi-Civita connection, geodesics, the Riemann tensor, Bianchi identities. 3 Einstein's equations: why these equations? The Einstein-Hilbert action, the stress-energy tensor, the Newtonian limit, the cosmological constant. 4 Symmetries: what does a Killing vector conserve? Killing vectors, conserved quantities, Lie derivatives. Part II Exact solutions. 5 Schwarzschild in full: what is the global geometry? Kruskal coordinates, Penrose diagrams, Birkhoff's theorem. 6 Charged and rotating black holes: what is the Kerr metric? Reissner-Nordström and Kerr, ergoregions, horizons, the no-hair theorems. 7 Stars: what is the largest mass of a neutron star? The TOV equation and the Buchdahl bound. 8 Cosmological spacetimes: what is the global structure of the universe? FLRW, de Sitter and anti-de Sitter. Part III Global methods. 9 Causal structure: what can influence what? Causal curves, global hyperbolicity, Cauchy surfaces. 10 Geodesic congruences: why do light rays focus? The Raychaudhuri equation and energy conditions. 11 Singularity theorems: must spacetimes end? Trapped surfaces and the theorems of Penrose (1965) and Hawking. 12 Black hole mechanics: what are the laws of black holes? The area theorem and the four laws (thermodynamics in R4 and R6). Part IV The initial value problem. 13 The Cauchy problem: is general relativity deterministic? Constraints, the 3+1 split, Choquet-Bruhat's theorem (numerical methods in R7). 14 Stability of spacetimes: is Minkowski space stable, and Kerr? Christodoulou-Klainerman and the black-hole stability results to 2026. 15 Gravitational radiation: how is energy carried away? Asymptotic flatness, the Bondi mass, the post-Newtonian expansion (detail in R5).

**Experiments.** Real data: the measured neutron-star masses and radii from NICER (published results) and from GW170817, against TOV mass-radius curves for published equations of state; the masses of the heaviest known neutron stars from pulsar timing (ATNF catalogue and the published values); the EHT images of M87* and Sgr A* against Kerr shadows; the gravitational-wave events of GWOSC, whose final masses and spins the reader compares with the Kerr bound; the precession of the S2 star near Sgr A* measured by the GRAVITY collaboration (Astronomy and Astrophysics, 2020).

**Simulations.** `tensor`: symbolic computation of Christoffel symbols and curvature from a metric in Go; check: the Schwarzschild and Kerr metrics are Ricci-flat and the Kretschmann scalar of Schwarzschild equals 48G²M²/(c⁴r⁶). `tov`: integrates the TOV equation for polytropes and tabulated equations of state; check: the Buchdahl bound and the Newtonian limit (Lane-Emden). `kerrgeo`: geodesics in Kerr; check: the prograde and retrograde ISCO radii against the Bardeen-Press-Teukolsky formula. `penrose`: draws Penrose diagrams by conformal compactification; check: null lines at 45 degrees. `raychaudhuri`: integrates the expansion of a congruence; check: focusing in finite affine parameter under the null energy condition.

**Recent research.** Gravitational waves were detected on 14 September 2015 (GW150914) and the 2017 Nobel Prize went to Weiss, Barish and Thorne. The 2020 Nobel Prize went half to Roger Penrose for showing that black hole formation is a robust prediction of general relativity, and half to Reinhard Genzel and Andrea Ghez for the supermassive compact object at the centre of the Galaxy. Black-hole stability: Hintz and Vasy proved the nonlinear stability of slowly rotating Kerr-de Sitter black holes (Acta Mathematica, 2018); Dafermos, Holzegel, Rodnianski and Taylor posted a proof of the nonlinear stability of the Schwarzschild family with codimension-three data (2021); Giorgi, Klainerman and Szeftel proved the nonlinear stability of slowly rotating Kerr (Pure and Applied Mathematics Quarterly, 2024); Häfner, Hintz and Vasy posted the linear stability of Kerr across the full subextremal range (arXiv 2506.21183, 2025); and Hintz posted a proof of nonlinear stability for the full subextremal range in June 2026 (arXiv 2606.28253), which the volume presents as a preprint. Open problems: strong cosmic censorship and the Cauchy horizon of Kerr, extremal black holes, and the final state of collapse.

**Sources.** Carroll, *Spacetime and Geometry* (2004); Wald, *General Relativity* (1984); Misner, Thorne and Wheeler, *Gravitation* (1973); Poisson, *A Relativist's Toolkit* (2004).

**Lean.** Mathlib has smooth manifolds, tangent bundles and vector fields, but not, in December 2026, a general theory of the Levi-Civita connection, the Riemann curvature tensor or Lorentzian geometry; Physlib's general-relativity part is an early API map. Lean boxes therefore check statements in coordinates: that the Schwarzschild and Kerr metrics solve the vacuum equations (a computation that can be checked by a verified polynomial identity), the Raychaudhuri equation for a given congruence, and the Buchdahl bound as an inequality. Physlib's causality folder (`Physlib/Relativity/Causality`) supports the causal-structure statements in Minkowski space. The singularity theorems and the stability proofs are far from formalization; the volume says so and gives references.

**Links.** Math 3.0: math3:G8 (Riemannian geometry), math3:G4 (manifolds), math3:C15 (general relativity), math3:C40 (black hole stability), math3:N9 (PDE for the Cauchy problem). Opens: R4, R5, R6, R8, H17 String Theory, A8 Cosmology and A16 Compact Objects and High-Energy Astrophysics.

## Research

### R4 Black Holes

```yaml
code: R4
title: Black Holes
slug: black-holes
shelf: R
level: research
prereqs: [R3]
math3: [math3:C40]
pages: 450
physh: ["Gravitation, Cosmology & Astrophysics"]
status: planned
state: 2026-12
```

**Why read it.** In 2019 the Event Horizon Telescope showed the shadow of the black hole M87*, and in 2022 that of Sgr A* at the centre of the Galaxy. Gravitational-wave detectors now record hundreds of black-hole mergers and hear the ringing of the final black hole. This volume teaches the theory of black holes that these data test: their mechanics, their vibrations, their shadows and their thermodynamics.

**Milestone.** The quasinormal modes of Kerr black holes and the shadow of a Kerr black hole, computed and compared with the ringdown of GW250114 and with the EHT images of M87* and Sgr A*, together with the area theorem tested on the same gravitational-wave event.

**Chapters.** 1 What a black hole is: how do you define one? Event horizons, trapped surfaces, apparent horizons. 2 Uniqueness: why are black holes so simple? The no-hair theorems and their assumptions. 3 Kerr geometry in depth: what does spin do? Ergoregions, frame dragging, the Carter constant and separability. 4 Energy extraction: can you mine a black hole? The Penrose process, superradiance and the Blandford-Znajek mechanism. 5 Black-hole mechanics: why do black holes obey thermodynamic laws? The four laws, the area theorem, the first law (Hawking temperature in R6). 6 Perturbations: how does a black hole ring? The Regge-Wheeler, Zerilli and Teukolsky equations. 7 Quasinormal modes: what are the tones? Computing frequencies, overtones, black-hole spectroscopy. 8 Shadows and photon rings: what did the EHT see? Null geodesics, the critical curve, photon subrings and polarization. 9 Astrophysical black holes: how do you weigh them? X-ray binaries, stellar orbits, the Galactic Centre, Gaia astrometric black holes (accretion physics in A16). 10 Black-hole populations: where do merging black holes come from? Mass and spin distributions from gravitational-wave catalogues, the pair-instability gap. 11 Beyond Kerr: what would a deviation look like? Hairy black holes, exotic compact objects, echoes. 12 Open problems: the interior, strong cosmic censorship and the information problem (R6, X1).

**Experiments.** Open data: EHT public data products and images for M87* and Sgr A* (eventhorizontelescope.org); gravitational-wave strain and posterior samples from GWOSC for the GWTC catalogues, including GW150914, GW231123 and GW250114; Gaia DR3 astrometry from the ESA Gaia archive for the astrometric black holes Gaia BH1, BH2 and BH3; stellar orbits around Sgr A* from the published tables of the GRAVITY collaboration and of Ghez's group; X-ray binary masses from published compilations.

**Simulations.** `qnm`: computes Schwarzschild and Kerr quasinormal frequencies by the Leaver continued-fraction method; check: the fundamental l = m = 2 Schwarzschild mode Mω ≈ 0.3737 - 0.0890i. `ringdown`: fits damped sinusoids to the post-merger part of a GWOSC event; check: the recovered mass and spin agree with the published posteriors within errors. `shadow`: ray-traces the shadow of a Kerr black hole; check: the Schwarzschild shadow radius √27 GM/c² and the Bardeen curve for spin. `penroseproc`: computes the energy gain of the Penrose process; check: the maximum efficiency about 20.7 percent for an extremal hole. `superradiance`: solves the scalar wave equation in Kerr; check: amplification for ω < mΩ_H. `areatheorem`: computes initial and final horizon areas from posterior samples; check: the area grows for GW150914-like samples.

**Recent research.** The EHT published the first image of M87* in 2019, its polarization in 2021, the image of Sgr A* in 2022 and the polarization of Sgr A* on 27 March 2024 (Astrophysical Journal Letters 964, L25 and L26). In September 2025 the EHT reported that the polarization pattern of M87* changed direction between the 2017, 2018 and 2021 observations (arXiv 2509.24593, Astronomy and Astrophysics). The GRAVITY collaboration measured the gravitational redshift (2018) and Schwarzschild precession (2020) of the star S2. The Gaia mission found dormant black holes in binaries, among them Gaia BH3 with about 33 solar masses (Astronomy and Astrophysics, April 2024). Gravitational waves: the area theorem was first tested with GW150914 (Isi et al., Physical Review Letters, 2021); GW231123 is probably the most massive binary black hole merger seen so far (GWTC-4.0, 2025); GW250114, with a signal-to-noise ratio near 80, confirmed Hawking's area law with high confidence and showed at least two ringdown modes (Physical Review Letters 135, 111403, 2025). Open problems: black-hole spectroscopy with many modes, the origin of black holes in the pair-instability gap, and tests of the Kerr hypothesis with photon rings.

**Sources.** Frolov and Novikov, *Black Hole Physics: Basic Concepts and New Developments* (1998); Chandrasekhar, *The Mathematical Theory of Black Holes* (1983); Berti, Cardoso and Starinets, "Quasinormal modes of black holes and black branes" (Classical and Quantum Gravity, 2009); Poisson, *A Relativist's Toolkit* (2004).

**Lean.** Lean boxes check the photon sphere and shadow radius of Schwarzschild, the area of the Kerr horizon as a function of mass and spin and its monotonicity in the Penrose process, the efficiency bound of the Penrose process, and the superradiance condition. Quasinormal modes rest on numerical continued fractions with no formal error bound, and the no-hair theorems need Lorentzian geometry that Mathlib lacks. Physlib has no black-hole content beyond the early general-relativity part.

**Links.** Math 3.0: math3:C40 (black hole stability), math3:C15 (general relativity), math3:N12 (spectral theory for quasinormal modes), math3:N23 (special functions and asymptotics). Opens no volume on the catalogue; connects to A16, R6, X1 and X4.

### R5 Gravitational Waves

```yaml
code: R5
title: Gravitational Waves
slug: gravitational-waves
shelf: R
level: research
prereqs: [R3]
math3: [math3:C6]
pages: 450
physh: ["Gravitation, Cosmology & Astrophysics"]
status: planned
state: 2026-12
```

**Why read it.** Since 2015, laser interferometers have recorded the mergers of black holes and neutron stars, and in 2023 pulsar timing arrays found evidence of a background of waves at frequencies of nanohertz. This volume teaches the theory of the sources, the physics of the detectors and the data analysis, and you do the analysis yourself on open data.

**Milestone.** A binary black hole merger found by matched filtering in open LIGO data, its parameters estimated by Bayesian inference and compared with the published catalogue values, and the Hellings-Downs correlation computed and compared with the 2023 pulsar timing array results.

**Chapters.** Part I Sources. 1 Waves in general relativity: what is a gravitational wave? Linearized theory, the TT gauge, energy carried by waves. 2 The post-Newtonian binary: how does the chirp evolve? Post-Newtonian expansion, the chirp mass, spin and precession. 3 Merger and ringdown: what happens at the end? Effective-one-body and phenomenological waveforms, numerical relativity (R7). 4 Neutron star binaries: what does matter add? Tidal deformability, kilonovae and the equation of state. 5 Other sources: what else could be heard? Supernovae, spinning neutron stars, cosmic strings, stochastic backgrounds. Part II Detectors. 6 Laser interferometers: how do you measure 10⁻¹⁹ m? Michelson interferometers, Fabry-Pérot arms, power and signal recycling. 7 Noise: what limits a detector? Seismic, thermal and quantum noise, squeezed light. 8 The detector network: why do you need several detectors? LIGO, Virgo, KAGRA, sky localization, the plans for LIGO-India, Einstein Telescope and Cosmic Explorer. 9 Space detectors: why go to space for low frequencies? LISA, its design and its sources. 10 Pulsar timing arrays: how does a galaxy-sized detector work? Timing residuals, red noise, the Hellings-Downs curve. Part III Data analysis. 11 Matched filtering: how do you find a signal in noise? Whitening, template banks, signal-to-noise ratio, false alarm rates. 12 Parameter estimation: how do you measure masses and spins? Bayesian inference, MCMC and nested sampling. 13 Populations and cosmology: what do hundreds of events say? Mass distributions, rates, standard sirens and the Hubble constant. 14 Multimessenger astronomy: what did GW170817 teach? The binary neutron star with a gamma-ray burst and kilonova (full treatment in X4).

**Experiments.** Open data: strain data and event releases from GWOSC, analysed with the reader's Go code and compared with PyCBC, GWpy and Bilby; the GWTC catalogues with their posterior samples; the NANOGrav 15-year data set (published on Zenodo); pulsar parameters from the ATNF catalogue; the published LISA science requirements; a home Michelson interferometer from E3, used to measure the vibration of a table and to discuss seismic isolation.

**Simulations.** `pnchirp`: a post-Newtonian inspiral waveform; check: the leading-order frequency evolution and the chirp mass recovery. `matchedfilter`: whitens GWOSC data and runs a template bank; check: finds GW150914 with a signal-to-noise ratio near the published value. `pe`: a Metropolis-Hastings or nested sampler for masses; check: the posterior of the chirp mass for GW150914 against the GWTC values. `noisebudget`: computes a detector noise curve from seismic, thermal and shot noise; check: the shot-noise and radiation-pressure limit meeting at the standard quantum limit. `hellingsdowns`: simulates timing residuals for an array of pulsars with an isotropic background; check: the correlations follow the Hellings-Downs curve. `skyloc`: triangulates a source from arrival times at three detectors; check: the localization area shrinks as published when Virgo is added.

**Recent research.** The fourth observing run (O4) of LIGO, Virgo and KAGRA ran from 24 May 2023 to 18 November 2025 in three parts, O4a, O4b and O4c. The GWTC-4.0 catalogue (2025) added 128 new candidates from O4a, for a total of 218, including GW231123, probably the most massive binary black hole merger seen so far. GWTC-5.0 (26 May 2026) added 161 events from O4b, and the O4c candidates were still under analysis in December 2026. The plans and dates for O5 were being reassessed. GW250114, the loudest event so far, tested the area theorem and found more than one ringdown mode (Physical Review Letters, 2025). On 29 June 2023 NANOGrav (15-year data), EPTA with InPTA, PPTA and CPTA reported evidence for the Hellings-Downs correlation of a nanohertz background, at about 3 to 4 standard deviations for NANOGrav; the MeerKAT pulsar timing array reported evidence at 3.4 standard deviations in its 4.5-year data, and the combined IPTA third data release was in preparation. ESA adopted LISA in January 2024, with launch planned around 2035 on Ariane 6 and OHB as prime contractor; NASA's share was cut to zero in the US budget request for 2026, restored by Congress in the appropriations law of 23 January 2026, and proposed for cuts again for 2027, while ESA began work on backup contributions in May 2026. Earlier landmarks: GW150914 (2015), GW170817 with its kilonova (2017) and the 2017 Nobel Prize. Open problems: the source of the nanohertz background (supermassive black hole binaries or new physics), the formation channels of merging black holes, the neutron-star equation of state, and the design of third-generation detectors.

**Sources.** Maggiore, *Gravitational Waves*, volume 1 (2008) and volume 2 (2018); Creighton and Anderson, *Gravitational-Wave Physics and Astronomy* (2011); Saulson, *Fundamentals of Interferometric Gravitational Wave Detectors* (2nd edition, 2017).

**Lean.** Lean boxes check the TT projection of a plane wave, the quadrupole formula for a circular binary as algebra, the leading-order chirp equation and its solution, and the Hellings-Downs curve as a closed-form integral over the sky. Matched filtering is linear algebra over finite samples that Mathlib supports; Bayesian parameter estimation and detector noise rest on numerics and data with no formal support. Physlib has tensor tools but no gravitational-wave content.

**Links.** Math 3.0: math3:C15 (general relativity), math3:C6 (signal processing), math3:P2 (statistics), math3:C13 (Monte Carlo methods). Opens: R7 Numerical Relativity and X4 Multi-Messenger Astrophysics.

### R6 Quantum Fields in Curved Spacetime

```yaml
code: R6
title: Quantum Fields in Curved Spacetime
slug: quantum-fields-in-curved-spacetime
shelf: R
level: research
prereqs: [R3, H2]
math3: [math3:C16]
pages: 420
physh: ["Gravitation, Cosmology & Astrophysics", "Particles & Fields"]
status: planned
state: 2026-12
```

**Why read it.** In 1974 Hawking found that black holes are not black: quantum fields near a horizon make them glow with a thermal spectrum. The same physics makes an accelerated observer feel a warm bath and makes the expanding universe create particles. This volume teaches quantum field theory on a curved background, the step between general relativity and a full theory of quantum gravity, and it reaches the 2019 computation of the Page curve.

**Milestone.** Hawking radiation derived from Bogoliubov transformations of a quantum field in a collapsing-star spacetime, with the Hawking temperature ħc³/(8πGMk_B), the Unruh effect for accelerated observers, and the Page curve of black-hole evaporation from the island formula.

**Chapters.** 1 Quantum fields in flat space, revisited: what is a particle? Mode expansions, vacua and Fock spaces (from H2 and H3). 2 Fields on curved backgrounds: how do you quantize when there is no unique time? Globally hyperbolic spacetimes and the algebraic approach. 3 Bogoliubov transformations: how can a vacuum contain particles? Mixing of positive and negative frequencies. 4 The Unruh effect: does an accelerated detector see a thermal bath? Rindler space and the Unruh-DeWitt detector. 5 Cosmological particle creation: does expansion make particles? Fields in FLRW and de Sitter space, the origin of inflationary perturbations (A10). 6 Hawking radiation: why does a black hole glow? Hawking's derivation, the temperature and the greybody factors. 7 Black-hole thermodynamics: what is the entropy of a black hole? Bekenstein-Hawking entropy and the generalized second law. 8 The stress tensor: how do quantum fields curve spacetime back? Renormalized stress tensors, semiclassical gravity, back-reaction. 9 Evaporation and information: what happens to information? The information problem and the Page curve. 10 Islands and replica wormholes: how was the Page curve computed? Quantum extremal surfaces and the island formula (holography in X2). 11 Analog gravity: can you make a horizon in a lab? Sonic horizons in fluids and condensates. 12 Open problems: the final state of evaporation, the nature of black-hole microstates, and the step to quantum gravity (X1).

**Experiments.** Real data from published analog experiments: stimulated Hawking emission at a white-hole horizon in a water tank (Weinfurtner et al., Physical Review Letters, 2011); spontaneous Hawking radiation in a Bose-Einstein condensate (Steinhauer, Nature Physics, 2016; Muñoz de Nova et al., Nature, 2019), with its temperature and correlations; a quantum field simulator for curved spacetimes with a condensate (Viermann et al., Nature, 2022). Cosmological data: the temperature and polarization power spectra of the cosmic microwave background from the Planck Legacy Archive, against the nearly scale-invariant spectrum of inflationary perturbations.

**Simulations.** `bogoliubov`: computes Bogoliubov coefficients for a field in a time-dependent box and in an expanding universe; check: the particle number for a sudden change against the analytic result. `unruh`: the response of an Unruh-DeWitt detector on a uniformly accelerated path; check: the Planckian response at T = ħa/(2πck_B). `hawking`: evaporation of a Schwarzschild black hole with greybody factors in the geometric optics limit; check: the lifetime scales as M³. `pagecurve`: a toy model of evaporation (random unitary qubit model); check: the entanglement entropy of the radiation rises and falls with the turnover at half the qubits. `sonic`: phonons in a flowing condensate with a sonic horizon (Bogoliubov-de Gennes); check: the correlation pattern across the horizon.

**Recent research.** In 2019 Penington and, independently, Almheiri, Engelhardt, Marolf and Maxfield computed the Page curve of an evaporating black hole using quantum extremal surfaces; the replica-wormhole derivation of the island formula followed in 2019 and 2020, and Almheiri, Hartman, Maldacena, Shaghoulian and Tajdini reviewed it (Reviews of Modern Physics, 2021). Analog experiments observed spontaneous Hawking radiation in a condensate (2016) and its thermal spectrum (2019). Open problems: whether the island results extend to realistic black holes in four dimensions, the observation of the Unruh effect, and the role of semiclassical gravity at the end of evaporation.

**Sources.** Birrell and Davies, *Quantum Fields in Curved Space* (1982); Wald, *Quantum Field Theory in Curved Spacetime and Black Hole Thermodynamics* (1994); Parker and Toms, *Quantum Field Theory in Curved Spacetime* (2009); Almheiri et al., "The entropy of Hawking radiation" (Reviews of Modern Physics, 2021).

**Lean.** Lean boxes check the Bogoliubov identities |α|² - |β|² = 1 for a single mode, the Planck form of the Unruh response from a contour integral (Mathlib's complex analysis supports the residue computation in simple cases), and the Hawking temperature formula with units. Quantum field theory on curved spacetime needs operator-valued distributions on manifolds, which neither Mathlib nor Physlib has. Physlib's QFT and Lorentz-group parts support the flat-space chapter.

**Links.** Math 3.0: math3:C16 (quantum field theory), math3:C15 (general relativity), math3:N14 (operator algebras for the algebraic approach). Opens: X1 Quantum Gravity; connects to X2, X3 and A10.

### R7 Numerical Relativity

```yaml
code: R7
title: Numerical Relativity
slug: numerical-relativity
shelf: R
level: research
prereqs: [R5, F11]
math3: [math3:C10]
pages: 400
physh: ["Gravitation, Cosmology & Astrophysics"]
status: planned
state: 2026-12
```

**Why read it.** Einstein's equations cannot be solved by hand for two black holes that merge. In 2005 the first full simulations of a binary black hole merger succeeded, and today the waveforms of every detected merger are checked against supercomputer simulations. This volume teaches how to put Einstein's equations on a computer and lets you evolve spacetimes of your own.

**Milestone.** A binary black hole evolved through merger with the BSSN equations and moving punctures at modest resolution, with its gravitational waveform extracted and compared with an SXS catalogue waveform for the same parameters.

**Chapters.** 1 Why numerical relativity: what can only a computer do? The two-body problem in general relativity and the history to 2005. 2 The 3+1 split: how do you turn spacetime into evolution? Lapse, shift, the ADM equations and the constraints. 3 Initial data: how do you start a simulation? The conformal method, Bowen-York data, punctures. 4 Hyperbolicity: why did early codes crash? Well-posed formulations, BSSN and the generalized harmonic formulation. 5 Gauge choices: how do you keep the grid alive? 1+log slicing, Gamma-driver shift, moving punctures. 6 Numerical methods: how do you discretize Einstein's equations? Finite differences, spectral methods, mesh refinement, convergence tests. 7 Horizons and excision: how do you find a black hole on a grid? Apparent horizon finders, excision. 8 Wave extraction: how do you read the waveform? Weyl scalars, Cauchy-characteristic extraction, memory. 9 Binary black holes: what do mergers show? Recoil kicks, final spin, waveform catalogues. 10 Matter: how do you add neutron stars? Relativistic hydrodynamics, magnetic fields, neutrinos. 11 Collapse and critical phenomena: what happens at the threshold of black-hole formation? Choptuik scaling. 12 Waveform models: how are simulations used in data analysis? Surrogates, phenomenological and effective-one-body models calibrated to numerical relativity.

**Experiments.** Open data: the SXS waveform catalogue (data.black-holes.org), whose third release contains 3,756 simulations (Classical and Quantum Gravity 42, 195017, 2025); the Einstein Toolkit, an open code that the reader runs on a small grid on a project server; GWOSC events compared with the matching catalogue waveforms; published recoil and final-spin fits.

**Simulations.** `wave3p1`: the scalar wave equation in 3+1 form with finite differences; check: fourth-order convergence. `oppenheimer`: spherical collapse of dust; check: the Oppenheimer-Snyder solution. `choptuik`: spherical scalar-field collapse with mesh refinement; check: the critical exponent near 0.37 for the black-hole mass. `bssn1d`: the BSSN equations in spherical symmetry for a single puncture; check: the constraint violation converges to zero at the expected order and the horizon area stays constant. `bbh`: a coarse binary black hole run on a project server with the Einstein Toolkit, driven and analysed by Go tools; check: the waveform overlap with the SXS waveform of the same mass ratio. `kick`: recoil from published fits; check: the superkick configuration gives velocities of thousands of km/s.

**Recent research.** Pretorius evolved a binary black hole through merger in 2005 (Physical Review Letters), and the moving-puncture method followed in 2006 (Campanelli, Lousto, Marronetti and Zlochower; Baker, Centrella, Choi, Koppitz and van Meter). Simulations of binary neutron stars model GW170817 and its kilonova. The third SXS catalogue (2025) contains 3,756 simulations. The loud event GW250114 (2025) was compared with numerical-relativity waveforms in its tests of the ringdown. Open problems: waveforms accurate enough for third-generation detectors and LISA, high mass ratios and high spins, and the microphysics of neutron-star mergers.

**Sources.** Baumgarte and Shapiro, *Numerical Relativity: Solving Einstein's Equations on the Computer* (2010); Alcubierre, *Introduction to 3+1 Numerical Relativity* (2008); Shibata, *Numerical Relativity* (2016); Gourgoulhon, *3+1 Formalism in General Relativity* (2012).

**Lean.** Lean boxes check the 3+1 decomposition identities in coordinates for given metrics, the conformal transformation of the Hamiltonian constraint, the consistency and order of the finite-difference stencils, and the energy estimate for the wave equation that underlies convergence. The well-posedness of BSSN and the convergence of full simulations have no Lean support; Mathlib lacks the hyperbolic PDE theory (see math3:N22).

**Links.** Math 3.0: math3:C10 (numerical PDE), math3:N22 (evolution equations), math3:C15 (general relativity). Opens no volume on the catalogue; connects to X4 and R5.

### R8 Testing Gravity

```yaml
code: R8
title: Testing Gravity
slug: testing-gravity
shelf: R
level: research
prereqs: [R3]
math3: []
pages: 400
physh: ["Gravitation, Cosmology & Astrophysics", "Atomic, Molecular & Optical"]
status: planned
state: 2026-12
```

**Why read it.** General relativity has passed every test for more than a century, from the Solar System to merging black holes. Yet it does not fit with quantum theory, and dark energy and dark matter suggest that something is missing. This volume teaches how to test gravity: the frameworks that parametrize deviations, the experiments from torsion balances to atomic clocks and pulsars, and the bounds of December 2026.

**Milestone.** The parametrized post-Newtonian (PPN) framework with the measured bounds on γ and β, the equivalence principle tested to about 10⁻¹⁵ by MICROSCOPE, and the binary-pulsar and gravitational-wave tests in the strong field, each re-derived from published data.

**Chapters.** 1 Why test gravity: what could be wrong with general relativity? Theoretical motives and the space of alternatives. 2 The equivalence principle: do all bodies fall alike? Weak, Einstein and strong forms; torsion balances, lunar laser ranging, MICROSCOPE, atom interferometers. 3 Clocks and redshift: how do clocks test gravity? Gravity Probe A, Galileo satellites in eccentric orbits, optical clocks at centimetre heights. 4 The PPN framework: how do you parametrize deviations? The PPN parameters and what each test measures. 5 Solar System tests: how well do light bending and time delay fit? Cassini, VLBI, planetary ephemerides, Gravity Probe B. 6 Short-range gravity: does the inverse-square law hold at a micrometre? Torsion pendulums and Yukawa bounds. 7 Binary pulsars: how does a pulsar test strong fields? Post-Keplerian parameters, the Hulse-Taylor pulsar, the double pulsar. 8 Gravitational-wave tests: what do mergers say? The speed of gravity from GW170817, parametrized inspiral tests, ringdown tests, polarization tests. 9 The Galactic Centre and black-hole images: how do stellar orbits and shadows test GR? S2 redshift and precession, EHT shadow sizes. 10 Alternative theories: what are the main contenders? Scalar-tensor, massive gravity, Horndeski and their constraints after GW170817. 11 Gravity on cosmological scales: does gravity change at large distances? Modified gravity and dark energy tests (cosmology in A14). 12 Open problems: what would a failure look like, and where to look next?

**Experiments.** Real and open data: lunar laser ranging normal points from the International Laser Ranging Service (ILRS); the MICROSCOPE final result, η(Ti, Pt) = [-1.5 ± 2.3 (stat) ± 1.5 (syst)] × 10⁻¹⁵ (Touboul et al., Physical Review Letters 129, 121102, 2022); the Cassini bound γ - 1 = (2.1 ± 2.3) × 10⁻⁵ (Bertotti, Iess and Tortora, 2003); the Gravity Probe B results (Everitt et al., Physical Review Letters, 2011); redshift tests with the eccentric Galileo satellites (Delva et al., Physical Review Letters, 2018; Herrmann et al., Physical Review Letters, 2018); optical clocks at 33 cm height difference (Chou et al., Science, 2010) and across a millimetre-scale atomic sample (Bothwell et al., Nature 602, 420, 2022); an atom-interferometer test of the equivalence principle at 10⁻¹² (Asenbaum et al., Physical Review Letters, 2020); the double pulsar timing (Kramer et al., Physical Review X, 2021) and pulsar parameters from the ATNF catalogue; GWOSC data and the LVK tests of general relativity; the GW170817 and GRB 170817A arrival times; the GRAVITY results on S2 (2018, 2020).

**Simulations.** `ppn`: computes light deflection, Shapiro delay and perihelion shift in the PPN metric; check: the GR values at γ = β = 1. `torsion`: a torsion-balance model with a Yukawa force; check: the sensitivity curve against a published bound. `llr`: fits a simple Earth-Moon model to ILRS normal points; check: the residual scatter and the Nordtvedt term sensitivity. `postkepler`: computes the post-Keplerian parameters of a binary pulsar; check: the double pulsar's measured periastron advance and Shapiro parameters within errors. `gwspeed`: computes the bound on the speed of gravity from the GW170817 and GRB delay; check: the published bound of about 10⁻¹⁵. `redshift`: clock redshift for an eccentric orbit; check: the amplitude of the periodic term for Galileo satellites 5 and 6.

**Recent research.** MICROSCOPE published its final test of the weak equivalence principle in 2022, at the 10⁻¹⁵ level. Optical clocks measured the gravitational redshift across a millimetre (Bothwell et al., 2022). The double pulsar gave seven tests of general relativity, with the periastron advance and orbital decay to high precision (Kramer et al., 2021). GW170817 bounded the difference between the speed of gravity and of light to about one part in 10¹⁵ and removed many alternative theories. GRAVITY measured the redshift and Schwarzschild precession of S2 (2018, 2020). The LVK catalogues to GWTC-5.0 (2026) feed tests of general relativity with hundreds of events, and GW250114 (2025) allowed precise ringdown and area-law tests. Open problems: a test that could separate general relativity from its quantum extensions, gravity at sub-millimetre distances, and the gravitational interaction of quantum superpositions.

**Sources.** Will, *Theory and Experiment in Gravitational Physics* (2nd edition, 2018); Will, "The confrontation between general relativity and experiment" (Living Reviews in Relativity, 2014); Berti et al., "Testing general relativity with present and future astrophysical observations" (Classical and Quantum Gravity, 2015); Wex and Kramer, "Gravity tests with radio pulsars" (Universe, 2020).

**Lean.** Lean boxes check the PPN predictions for deflection, delay and perihelion as series expansions, the Eötvös parameter definitions, and the algebra of the post-Keplerian parameters as functions of the masses. The fits to data have no formal support. Physlib has no PPN content; its units checks apply to every displayed equation.

**Links.** Math 3.0: math3:C15 (general relativity), math3:P2 (statistics), math3:P7 (mathematical statistics for parameter bounds). Opens no volume on the catalogue; connects to A14, Q12 and X1.

## Coverage

The `physh` fields of shelf R cover four APS PhySH disciplines. The table gives the volumes at each level; coverage.md has the full table across all shelves.

| PhySH discipline | Undergraduate | Graduate | Research |
| --- | --- | --- | --- |
| General Physics | R1 | | |
| Gravitation, Cosmology & Astrophysics | R2 | R3 | R4, R5, R6, R7, R8 |
| Particles & Fields | | | R6 |
| Atomic, Molecular & Optical | | | R8 |

Gravitation, Cosmology & Astrophysics shares its home between this shelf, which holds gravitation, and shelf A, which holds astrophysics and cosmology. Shelf R gives the discipline one graduate volume (R3) and five research volumes. Particles & Fields and Atomic, Molecular & Optical have their main homes on shelves H and Q; shelf R adds to them through quantum fields in curved spacetime (R6) and through tests of gravity with clocks and atom interferometers (R8). General Physics is named by R1 because special relativity belongs to the core of every physics degree.

## Concept homes

Each concept below has its home on shelf R: the volume that defines and explains it in full. Other volumes recall it in a paragraph and link here. Concepts used here but homed elsewhere are linked, not re-homed: the covariant form of Maxwell's equations (E4), manifolds and tensors as mathematics (F9, math3:G4, math3:G8), quantization of free fields (H2), the cosmology of the expanding universe and of inflation (A3, A8, A10), accretion disks and relativistic jets (A16), neutron-star structure and the equation of state as astrophysics (A6, A16), multimessenger astronomy (X4), holography (X2) and quantum gravity (X1).

| Concept | Home |
| --- | --- |
| Postulates of special relativity, Michelson-Morley experiment | R1 |
| Lorentz transformations, rapidity, velocity addition | R1 |
| Time dilation, length contraction, relativity of simultaneity | R1 |
| Spacetime diagrams, light cones, proper time, twin paradox | R1 |
| Four-vectors, four-momentum, E = mc², invariant mass | R1 |
| Relativistic Doppler effect and aberration | R1 |
| Equivalence principle (first treatment) | R2 |
| Gravitational redshift, Pound-Rebka, GPS clock corrections | R2 |
| Schwarzschild metric, geodesics, ISCO | R2 |
| Perihelion precession, light deflection, Shapiro delay | R2 |
| Linearized gravity, quadrupole formula, Hulse-Taylor pulsar | R2 |
| Levi-Civita connection, Riemann tensor, Einstein's equations | R3 |
| Einstein-Hilbert action, stress-energy tensor | R3 |
| Killing vectors and conserved quantities | R3 |
| Kruskal coordinates, Penrose diagrams, Birkhoff's theorem | R3 |
| Reissner-Nordström and Kerr metrics | R3 |
| TOV equation, Buchdahl bound | R3 |
| Causal structure, global hyperbolicity | R3 |
| Raychaudhuri equation, energy conditions | R3 |
| Penrose and Hawking singularity theorems | R3 |
| Cauchy problem, stability of Minkowski and Kerr | R3 |
| No-hair theorems, black-hole uniqueness | R4 |
| Laws of black-hole mechanics, area theorem | R4 |
| Penrose process, superradiance | R4 |
| Black-hole perturbations, Teukolsky equation | R4 |
| Quasinormal modes, black-hole spectroscopy | R4 |
| Black-hole shadow, photon ring | R4 |
| Post-Newtonian waveforms, chirp mass | R5 |
| Interferometric detectors, detector noise, squeezed light in detectors | R5 |
| Pulsar timing arrays, Hellings-Downs curve | R5 |
| LISA | R5 |
| Matched filtering, Bayesian parameter estimation of signals | R5 |
| Standard sirens | R5 |
| Bogoliubov transformations, particle creation | R6 |
| Unruh effect | R6 |
| Hawking radiation, Bekenstein-Hawking entropy | R6 |
| Generalized second law | R6 |
| Page curve, islands, replica wormholes | R6 |
| Analog gravity | R6 |
| 3+1 formalism, ADM equations, constraints | R7 |
| BSSN and generalized harmonic formulations, moving punctures | R7 |
| Wave extraction, waveform catalogues | R7 |
| Choptuik critical collapse | R7 |
| Parametrized post-Newtonian framework | R8 |
| Tests of the equivalence principle (torsion balance, MICROSCOPE, atom interferometry, lunar laser ranging) | R8 |
| Tests of the inverse-square law at short range | R8 |
| Binary pulsar tests, post-Keplerian parameters | R8 |
| Gravitational-wave tests of general relativity, speed of gravity | R8 |
| Scalar-tensor and other alternative theories | R8 |

## Proposed changes

Applied to the catalogue on 2026-12-17: items 1 and 2. Item 3 needs no change.

1. **R6 prerequisites.** R6 needs the quantization of free fields, Fock spaces and the path integral, which are in H2 Quantum Field Theory. It does not need the renormalization of gauge theories in H3, except for the renormalized stress tensor, which R6 treats on its own. Proposal: R6 [R3, H2] in place of [R3, H3]. H2 is graduate and R6 is research, so the level rule holds.
2. **Math 3.0 prerequisites.** R4 uses math3:C40 Black Hole Stability, R5 uses math3:C6 Signal Processing, R6 uses math3:C16 Quantum Field Theory and R7 uses math3:C10 Numerical PDE in most chapters. Proposal: R4 math3 [math3:C40], R5 math3 [math3:C6], R6 math3 [math3:C16] and R7 math3 [math3:C10]. These do not change the physics graph.
3. **Split between R4 and A16, and between R5 and X4.** No change to the catalogue. R4 homes the theory of black holes (mechanics, perturbations, shadows); A16 homes accretion, jets and the astrophysics of compact objects. R5 homes the sources, detectors and data analysis of gravitational waves; X4 homes the joint analysis with light and neutrinos.
