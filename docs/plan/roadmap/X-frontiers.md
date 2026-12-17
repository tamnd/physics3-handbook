# Shelf X: Frontiers

Shelf X holds nine research programmes that join two or more shelves. No shelf owns them, and each one needs the research volumes of several shelves before it starts. All nine volumes are at research level (see levels.md) and carry the state of December 2026. The shelf has no undergraduate or graduate volumes, because each volume starts where research volumes of other shelves end. X1 Quantum Gravity follows R6 Quantum Fields in Curved Spacetime and H17 String Theory. X2 Holography follows H14 Conformal Field Theory and H17, and it opens X3 Quantum Information in Gravity and Many-Body Physics, which also needs Q10 Quantum Error Correction and Fault Tolerance and C15 Quantum Dynamics out of Equilibrium. X4 Multi-Messenger Astrophysics joins R5 Gravitational Waves, A16 Compact Objects and High-Energy Astrophysics and H8 Neutrino Physics. X5 The Dark Sector across Physics joins A13 Dark Matter, H12 Beyond the Standard Model and Q12 Quantum Metrology, Sensing and Clocks. X6 Machine Learning and Physics joins T11 Statistical Physics of Learning and C14 Tensor Networks and Many-Body Numerics. X7 Quantum Materials for Quantum Technology joins Q13 Quantum Computing Hardware and C12 Two-Dimensional and Moiré Materials. X8 Topology across Physics joins C10 Topological Phases of Matter, E12 Nanophotonics and Metamaterials and H16 Supersymmetry, Dualities and Generalized Symmetries. X9 Open Problems of Physics in 2026 is the capstone of the whole series: it collects the open problems of every shelf, with the home volume of each and the experiments that may settle it. A volume on this shelf homes only what is new in the joint view; the concepts that it uses keep their homes on the other shelves and are linked, not re-homed (see the Concept homes section). X6 gives Interdisciplinary Physics a research home and X9 gives General Physics a research home, as coverage.md expects. The Lean parts refer to Physlib (formerly PhysLean, earlier HepLean), the Lean 4 physics library at github.com/leanprover-community/physlib, on Lean v4.36.0 (see ../43-lean.md); most of this shelf has little formal support, and each volume says why. The reading paths that end on this shelf are in paths.md, and the prerequisite graph is in graph.md.

## Summary

| Code | Title | Level | Year | Pages | Milestone |
| --- | --- | --- | --- | --- | --- |
| X1 | Quantum Gravity | research | | 450 | Gravity as an effective field theory, and five approaches compared by the same questions |
| X2 | Holography | research | | 450 | The Ryu-Takayanagi formula and η/s = 1/4π against heavy-ion data |
| X3 | Quantum Information in Gravity and Many-Body Physics | research | | 420 | Black holes as the fastest scramblers: Hayden-Preskill, the chaos bound and holographic codes |
| X4 | Multi-Messenger Astrophysics | research | | 400 | GW170817 and TXS 0506+056 redone from public data |
| X5 | The Dark Sector across Physics | research | | 420 | One map of dark matter searches by mass, and dark energy after DESI DR2 |
| X6 | Machine Learning and Physics | research | | 380 | An audit of published machine-learning results in physics |
| X7 | Quantum Materials for Quantum Technology | research | | 380 | From material loss to qubit coherence, and the status of topological qubits |
| X8 | Topology across Physics | research | | 400 | Bulk-boundary correspondence in electrons, light, fluids and fields |
| X9 | Open Problems of Physics in 2026 | research | | 400 | 41 open problems with their home volumes and the experiments that may settle them |

Totals: 9 volumes, 3,700 pages. Undergraduate: none. Graduate: none. Research: 9 volumes, 3,700 pages.

## Research

### X1 Quantum Gravity

```yaml
code: X1
title: Quantum Gravity
slug: quantum-gravity
shelf: X
level: research
prereqs: [R6, H17]
math3: []
pages: 450
physh: ["Gravitation, Cosmology & Astrophysics", "Particles & Fields"]
status: planned
state: 2026-12
```

**Why read it.** General relativity and quantum field theory each pass every test in their own domain, but they do not fit together at the Planck scale. You learn what is known for certain: gravity as an effective field theory gives finite quantum corrections at low energy, and they can be computed today. You learn where that theory fails and how the main programmes try to complete it: string theory (from H17), loop quantum gravity, asymptotic safety, causal dynamical triangulations and holography (X2). You learn to compare these programmes by the same questions, and you see what telescopes and laboratories can and cannot say about them.

**Milestone.** The one-loop quantum correction to the Newtonian potential in the effective field theory of gravity (Donoghue, 1994; completed by Bjerrum-Bohr, Donoghue and Holstein, 2003), with the coefficient 41/(10π) of the term ħG/(r²c³), and a table that compares five approaches by the same questions: the ultraviolet completion, the black hole entropy, background independence, the matter content and the testable predictions.

**Chapters.** 1 The problem: why can you not just quantize the metric? Power counting with a coupling of negative mass dimension, the one-loop divergences of gravity with matter ('t Hooft and Veltman, 1974) and the two-loop divergence of pure gravity (Goroff and Sagnotti, 1986). 2 Gravity as an effective field theory: what can you compute without a full theory? The graviton, the expansion in curvature and the quantum correction to the Newtonian potential (Donoghue, 1994). 3 Gravitons and amplitudes: what does the S-matrix know? Weinberg's soft graviton theorem, the double copy and the classical limit recalled from H15. 4 Black holes as the test: what must any theory reproduce? The Bekenstein-Hawking entropy, Hawking radiation and the information problem recalled from R6, and the microstate count of strings recalled from H17. 5 Loop quantum gravity: what if space is made of quanta? Ashtekar variables, spin networks, the discrete area spectrum (Rovelli and Smolin, 1995) and black hole entropy with the Immirzi parameter. 6 Spin foams and loop quantum cosmology: does the big bang become a bounce? The EPRL spin foam model and the bounce of loop quantum cosmology (Ashtekar, Pawlowski and Singh, 2006). 7 Asymptotic safety: can gravity be its own ultraviolet completion? Weinberg's proposal (1979), the functional renormalization group (Reuter, 1998) and the fixed point found in truncations. 8 Sums over geometries: can spacetime emerge from simple pieces? Causal dynamical triangulations (Ambjørn, Jurkiewicz and Loll, from 2004), the scale-dependent spectral dimension and causal sets. 9 Holography as quantum gravity: is spacetime built from entanglement? AdS/CFT as a non-perturbative definition (X2) and the algebras of observables in gravity (Witten, 2022; Chandrasekaran, Longo, Penington and Witten, 2023). 10 Phenomenology: can a telescope or a laboratory see quantum gravity? Lorentz-violation limits from gamma-ray bursts, gravitational-wave dispersion (R8) and tabletop tests of gravity-induced entanglement recalled from Q15. 11 Comparison: which approach answers which question? The table of the milestone, with the open questions of each approach and the status of each in 2026.

**Experiments.** No experiment has seen a quantum effect of gravity. The data that bound quantum-gravity models: the Fermi observation of GRB 090510 (Abdo and others, Nature, 2009), where a 31 GeV photon from redshift 0.903 arrived within about one second of the low-energy photons and set a limit on linear Lorentz violation above the Planck energy (Fermi data from the Fermi Science Support Center); the TeV photons of GRB 221009A seen by LHAASO (2022); the speed of gravity from GW170817 and the dispersion tests of the LIGO-Virgo-KAGRA catalogues (recalled from R8, data from GWOSC); the short-range tests of the inverse-square law (R8). The proposed tabletop tests of gravity-induced entanglement (Bose and others, and Marletto and Vedral, both 2017) have not reached the needed regime; Q15 is their home.

**Simulations.** `newtonq`: the potential with the classical and the quantum corrections; check: the relative size of the quantum term equals (41/10π)(ℓ_P/r)², about 3 × 10⁻⁷⁰ at r = 1 m, and the classical term agrees with the post-Newtonian expansion of R2. `areaspec`: the area spectrum of loop quantum gravity, 8πγℓ_P² Σ√(j(j + 1)); check: the smallest eigenvalue, and the logarithm of the number of puncture states grows in proportion to the area. `frg`: the flow of the dimensionless Newton constant and cosmological constant in the Einstein-Hilbert truncation; check: the flow has a fixed point with positive coupling, and it has the classical behaviour near the Gaussian point. `cdt`: Monte Carlo of two-dimensional causal dynamical triangulations; check: the measured Hausdorff dimension approaches 2, in contrast to the value 4 of Euclidean dynamical triangulations. `grbdelay`: the arrival delay of a photon with a linear Lorentz-violating dispersion in an expanding universe (FLRW distances from A8); check: with the 31 GeV photon of GRB 090510 at redshift 0.903, the program reproduces the order of magnitude of the published limit.

**Recent research.** The island formula (2019) gave a semiclassical derivation of the Page curve (home in R6), and it changed the questions that quantum-gravity programmes must answer. Witten (2022) and Chandrasekaran, Longo, Penington and Witten (2023) showed that gravity changes the type of the algebra of observables near a black hole and in de Sitter space, which gives a definition of generalized entropy. The amplitudes programme (H15) computes the classical two-body dynamics of gravity from quantum scattering (Bern and others, 2019), and it uses the effective field theory of chapter 2. The swampland programme (H17) turns quantum-gravity consistency into constraints on low-energy physics. In asymptotic safety, Shaposhnikov and Wetterich (2010) used the fixed point to predict a Higgs mass near 126 GeV before the 2012 discovery; the status of such predictions depends on the truncation. Proposals for tabletop tests of gravity-induced entanglement continue (Q15), and no experiment has reached the needed mass and coherence.

**Sources.** Kiefer, *Quantum Gravity* (3rd edition, 2012); Rovelli and Vidotto, *Covariant Loop Quantum Gravity* (2014); Percacci, *An Introduction to Covariant Quantum Gravity and Asymptotic Safety* (2017); Donoghue, Ivanov and Shkerin, *EPFL Lectures on General Relativity as a Quantum Field Theory* (lecture notes, 2017).

**Lean.** Little support. The main Physlib library has only an API map for general relativity (`Physlib/Relativity/General`); the development part (`PhyslibAlpha/Relativity/General`) has coordinate metrics, Christoffel symbols, the Riemann and Ricci tensors, the Schwarzschild and Reissner-Nordström metrics and linearized gravity with its Newtonian limit. Lean boxes check the linearized field equations behind chapter 2, the Newtonian limit, the units of the Planck length and the mass dimension of Newton's constant in the power counting of chapter 1. No quantum theory of gravity has a formal statement, and the volume says so.

**Links.** Uses math3:C15 General Relativity, math3:C16 Quantum Field Theory and math3:G8 Riemannian Geometry. Opens no other volume; it connects to X2 Holography and X9 Open Problems of Physics in 2026.

### X2 Holography

```yaml
code: X2
title: Holography
slug: holography
shelf: X
level: research
prereqs: [H14, H17]
math3: [math3:N14]
pages: 450
physh: ["Particles & Fields", "Gravitation, Cosmology & Astrophysics", "Condensed Matter, Materials & Applied Physics", "Nuclear Physics"]
status: planned
state: 2026-12
```

**Why read it.** Holography says that a theory of gravity in a space with d + 1 dimensions is the same theory as a quantum field theory without gravity on its d-dimensional boundary. It is the best-defined non-perturbative theory of quantum gravity, and it is also a tool for strongly coupled matter. You learn the dictionary between the two sides, you compute entanglement entropy as the area of a surface, and you compare holographic predictions with data from heavy-ion collisions and from strange metals. You also learn where the method fails: the theories that it solves are not exactly the theories of nature.

**Milestone.** Two computations from gravity. The first is the Ryu-Takayanagi formula (2006) for an interval in AdS3, checked against the conformal field theory result (c/3) ln(L/ε) with the Brown-Henneaux central charge c = 3L/2G (1986). The second is the ratio η/s = 1/4π of shear viscosity to entropy density (Kovtun, Son and Starinets, 2005), compared with the values that Bayesian analyses extract from heavy-ion flow data (H13).

**Chapters.** 1 The holographic principle: why should gravity live on a boundary? The entropy bounds of Bekenstein, 't Hooft (1993) and Susskind (1995), and the area law for black hole entropy (R6). 2 Anti-de Sitter space: what is special about negative curvature? The geometry of AdS and its boundary, the Breitenlohner-Freedman bound and the Brown-Henneaux central charge. 3 The Maldacena conjecture: why are N = 4 super Yang-Mills theory and strings on AdS5 × S5 one theory? D3-branes (H17), the decoupling limit (Maldacena, 1997) and the limits of large N and strong coupling. 4 The dictionary: how do you compute a correlator from gravity? Gubser, Klebanov and Polyakov, and Witten (1998), the relation Δ(Δ − d) = m²L² and Witten diagrams. 5 Tests of the duality: how is a conjecture checked? Protected quantities, the integrability of the spectrum of N = 4 super Yang-Mills theory and numerical simulations of matrix models. 6 Thermal holography: what is a black brane? The Hawking-Page transition (1983), its reading as deconfinement (Witten, 1998) and the black brane as a plasma. 7 Holographic hydrodynamics: why is η/s = 1/4π? The Kovtun-Son-Starinets computation, the fluid-gravity correspondence, the corrections from higher-derivative gravity, and the comparison with the quark-gluon plasma (H13). 8 Entanglement and geometry: what does an area measure? The Ryu-Takayanagi formula, its covariant form (Hubeny, Rangamani and Takayanagi, 2007), quantum corrections and the view that connectivity of space comes from entanglement (Van Raamsdonk, 2010). 9 Holography for quantum matter: can a black hole model a strange metal? Holographic superconductors (Hartnoll, Herzog and Horowitz, 2008), the question of linear-in-temperature resistivity (C11) and the limits of the method. 10 Low-dimensional holography: what does a solvable model teach? AdS2, Jackiw-Teitelboim gravity and its relation to the SYK model (X3), and gravity as an average over theories (Saad, Shenker and Stanford, 2019). 11 Beyond anti-de Sitter: does holography work for the universe you live in? Flat-space and celestial holography, proposals for de Sitter space and the open problem of de Sitter in string theory (H17).

**Experiments.** No experiment tests the duality directly. The data that holographic models are compared with: the flow of heavy-ion collisions at RHIC and the LHC and the η/s values extracted from it (H13; HEPData), lattice QCD thermodynamics (H10) compared with the strong-coupling factor 3/4 of N = 4 super Yang-Mills theory (Gubser, Klebanov and Peet, 1996), the shear viscosity of the unitary Fermi gas of cold atoms, which is near the bound (Q8), and transport data of strange metals and cuprates (C11). Each comparison is stated with its limits: QCD is not N = 4 super Yang-Mills theory, and a strange metal has no known gravity dual.

**Simulations.** `rt`: geodesics in AdS3 and in the BTZ black hole; check: the geodesic length gives (c/3) ln(L/ε) for the vacuum and (c/3) ln[(β/πε) sinh(πL/β)] at temperature 1/β, the conformal field theory results. `bf`: a scalar field in AdS solved by shooting; check: the dimension from the falloff equals d/2 + √(d²/4 + m²L²), and modes grow when m²L² goes below −d²/4. `kss`: a graviton absorbed by a black brane; check: at low frequency the absorption cross-section equals the horizon area, which gives η/s = 1/4π. `hawkingpage`: the free energies of thermal AdS5 and of the AdS5 black hole; check: the transition is at horizon radius L and temperature 3/(2πL). `holosc`: the holographic superconductor in the probe limit; check: a condensate appears below a critical temperature and grows as (1 − T/T_c)^(1/2) near it.

**Recent research.** The island formula of 2019 used holographic tools to reproduce the Page curve of an evaporating black hole; its home is R6, and this volume gives the holographic side of the derivation. Saad, Shenker and Stanford (2019) showed that Jackiw-Teitelboim gravity is dual to a random matrix integral, which raised the question of whether gravity is dual to one theory or to an average over theories. Witten (2022) and Chandrasekaran, Longo, Penington and Witten (2023) recast generalized entropy in terms of von Neumann algebras of type II. Celestial holography, which describes flat-space scattering by a theory on the celestial sphere, grew after Strominger's lectures (2017). Higher-derivative gravity gives values of η/s below 1/4π (Brigante, Liu, Myers, Shenker and Yaida, 2008), so the value is not a universal bound. The 2022 claim of a "wormhole" on a quantum processor is discussed in X3.

**Sources.** Ammon and Erdmenger, *Gauge/Gravity Duality: Foundations and Applications* (2015); Năstase, *Introduction to the AdS/CFT Correspondence* (2015); Rangamani and Takayanagi, *Holographic Entanglement Entropy* (2017); Hartnoll, Lucas and Sachdev, *Holographic Quantum Matter* (2018).

**Lean.** Little support. Physlib has Lorentz tensors (`Physlib/Relativity/Tensors`) and, in its development part, a twisted free fermion conformal field theory with its Casimir energy and spectral zeta function (`PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion`). It has no anti-de Sitter geometry and no dictionary. Lean boxes check the algebra of Δ(Δ − d) = m²L² and the Breitenlohner-Freedman bound, the geodesic length formula as a calculus identity, and the units of η/s (ħ/k_B). The duality itself is a conjecture with no formal statement.

**Links.** Uses math3:G8 Riemannian Geometry, math3:N5 Complex Analysis and math3:N14 Operator Algebras. Opens X3 Quantum Information in Gravity and Many-Body Physics.

### X3 Quantum Information in Gravity and Many-Body Physics

```yaml
code: X3
title: Quantum Information in Gravity and Many-Body Physics
slug: quantum-information-in-gravity-and-many-body-physics
shelf: X
level: research
prereqs: [X2, Q10, C15]
math3: [math3:N14, math3:P9]
pages: 420
physh: ["Quantum Information, Science & Technology", "Gravitation, Cosmology & Astrophysics", "Condensed Matter, Materials & Applied Physics"]
status: planned
state: 2026-12
```

**Why read it.** Three questions now share one language: how a black hole hides information and gives it back, how an isolated many-body system comes to look thermal, and how a code protects a qubit. You learn scrambling, the bound on chaos, the SYK model and holographic codes, and you see how each idea connects gravity (X2), many-body dynamics (C15) and error correction (Q10). You also see which ideas were tested on quantum processors, and what such tests can and cannot show about gravity.

**Milestone.** Black holes as the fastest scramblers: the Hayden-Preskill protocol (2007), the bound λ_L ≤ 2πk_BT/ħ on the growth of out-of-time-order correlators (Maldacena, Shenker and Stanford, 2016) and the SYK model that reaches the bound at strong coupling, with the code of Pastawski, Yoshida, Harlow and Preskill (2015) as a model of the bulk of AdS as an error-correcting code.

**Chapters.** 1 Information and black holes: what does unitarity require? The information problem and the Page curve recalled from R6, and the entropies and channels of quantum information. 2 The Hayden-Preskill protocol: how fast does a black hole return a secret? Decoupling, random unitaries and the time to recover a diary thrown in after the Page time. 3 Scrambling: what is a fast scrambler? The logarithmic scrambling time (Sekino and Susskind, 2008) and the growth of operators. 4 Out-of-time-order correlators: how do you measure chaos in a quantum system? OTOCs, the quantum Lyapunov exponent and the butterfly velocity. 5 The chaos bound: why can nothing scramble faster than a black hole? Shock waves at the horizon (Shenker and Stanford, 2014) and the bound of Maldacena, Shenker and Stanford (2016). 6 The SYK model: which model is both solvable and maximally chaotic? Sachdev and Ye (1993), Kitaev (2015), the large-N solution, the residual entropy and the Schwarzian action (Maldacena and Stanford, 2016). 7 Spectra of chaos: what does a chaotic spectrum look like? Random matrices, the spectral form factor with its ramp and plateau, and Jackiw-Teitelboim gravity as a matrix integral (X2). 8 The bulk as a code: why is bulk reconstruction error correction? Almheiri, Dong and Harlow (2015), entanglement wedge reconstruction and the holographic code of 2015, with stabilizer codes from Q10. 9 Entanglement in many-body dynamics: how do entanglement growth and thermalization meet? Eigenstate thermalization, entanglement growth in random circuits and the measurement-induced transition recalled from C15, with their links to gravity. 10 Experiments on processors: what can a quantum computer show about gravity? OTOC measurements with trapped ions (Gärttner and others, 2017) and superconducting circuits (Mi and others, 2021), and the wormhole teleportation claim (Jafferis and others, 2022) with the reanalysis that followed. 11 Open questions: is the bulk a code all the way down? The status of the information problem, the conjectures that relate complexity to geometry, and what a test would need.

**Experiments.** The experiments of the field run on quantum processors and simulators, not on black holes. OTOCs were measured with trapped ions (Gärttner and others, Nature Physics, 2017) and with superconducting qubits (Mi and others, Science, 2021). A team reported traversable-wormhole dynamics in a learned SYK-like model on a superconducting processor (Jafferis and others, Nature, 2022); a 2023 reanalysis argued that the signal does not need gravity-like dynamics, and the volume reads both. The surface code below threshold on the Willow processor (Nature, December 2024; home in Q10) is the platform on which larger tests would run. The volume reanalyses the published figures of these experiments; it names no open data set for them, because the raw data are small and are released with each paper.

**Simulations.** `syk`: exact diagonalization of the SYK model with up to 24 Majorana fermions; check: the low-temperature entropy per Majorana fermion extrapolates toward the large-N value 0.2324, and the spectral form factor shows a dip, a ramp and a plateau. `otoc`: OTOCs in a chaotic spin chain and in a free-fermion chain; check: the chaotic chain shows a light cone with a butterfly velocity, and the free-fermion chain does not scramble. `hayden`: the Hayden-Preskill protocol with random unitaries on qubits; check: the decoding fidelity rises to near 1 once the collected radiation exceeds the size of the diary by a few qubits, as the decoupling bound predicts. `happy`: the five-qubit perfect tensor and a small holographic code; check: the logical qubit survives the erasure of any two physical qubits of the five-qubit code, and the entropy of a boundary region equals the number of bonds that its minimal cut crosses. `page`: random pure states of a bipartite system; check: the mean entanglement entropy follows Page's formula ln m − m/(2n) for m ≤ n (recalled from R6).

**Recent research.** The island formula (2019; home in R6) showed how the Page curve follows from semiclassical gravity, and the holographic code picture gave it a language of error correction. The bound on chaos (2016) and the SYK model made the comparison of black holes and quantum matter quantitative. The 2022 wormhole teleportation claim and its 2023 reanalysis became a case study in how a quantum simulation can and cannot test gravity. Measurement-induced phase transitions (home in C15) were observed on quantum processors and are linked to error correction. Algebras of type II (Witten, 2022; Chandrasekaran, Longo, Penington and Witten, 2023) gave a precise meaning to entropy in gravity. The conjectures that relate computational complexity to the volume or action of a wormhole (Stanford and Susskind, 2014, and later work) remain conjectures in 2026.

**Sources.** Harlow, *Jerusalem Lectures on Black Holes and Quantum Information* (Reviews of Modern Physics, 2016); Rosenhaus, *An Introduction to the SYK Model* (Journal of Physics A, 2019); Almheiri, Hartman, Maldacena, Shaghoulian and Tajdini, *The Entropy of Hawking Radiation* (Reviews of Modern Physics, 2021); Preskill, *Lecture Notes for Physics 219: Quantum Computation* (Caltech, updated over many years).

**Lean.** Partial support on the information side. The QuantumInfo library in the Physlib repository has the von Neumann and relative entropies, strong subadditivity and the data processing inequality (`QuantumInfo/Entropy`) and completely positive trace-preserving channels (`QuantumInfo/Channels`). Lean boxes use them for the entropy inequalities of chapters 1, 2 and 8, and they check the stabilizer conditions of the five-qubit code with Mathlib matrices. The gravity side and the SYK large-N solution have no formal support.

**Links.** Uses math3:P9 Random Matrices, math3:P5 Information Theory and math3:N14 Operator Algebras. Opens no other volume; it connects to X9 Open Problems of Physics in 2026.

### X4 Multi-Messenger Astrophysics

```yaml
code: X4
title: Multi-Messenger Astrophysics
slug: multi-messenger-astrophysics
shelf: X
level: research
prereqs: [R5, A16, H8]
math3: []
pages: 400
physh: ["Gravitation, Cosmology & Astrophysics", "Particles & Fields"]
status: planned
state: 2026-12
```

**Why read it.** One source seen with light, gravitational waves, neutrinos and cosmic rays tells more than each messenger alone. You learn how each messenger is made, how it travels and how it is detected, how alerts go from one observatory to another in seconds, and how joint analyses set the speed of gravity, measure the Hubble constant with sirens and find the sources of high-energy neutrinos. You also learn the statistics of coincidence, which decides whether two signals come from one source.

**Milestone.** Two joint detections redone from public data, each with the significance computed as in the original papers: the neutron star merger GW170817 with the gamma-ray burst GRB 170817A and the kilonova AT2017gfo (2017), and the neutrino IceCube-170922A with the flaring blazar TXS 0506+056 (2018).

**Chapters.** 1 Messengers: what does each one carry? Photons, gravitational waves, neutrinos and cosmic rays, with their horizons, their deflection and their timing. 2 Cosmic rays: where do the most energetic particles come from? The spectrum, the Greisen-Zatsepin-Kuzmin cutoff (1966), the large-scale dipole of the Pierre Auger Observatory (2017) and the Amaterasu event of the Telescope Array (2023). 3 High-energy neutrino astronomy: how does a cubic kilometre of ice see the sky? Cherenkov detection (E5), the astrophysical flux of IceCube (2013) and the KM3NeT detectors in the Mediterranean. 4 Neutrino sources: which objects make PeV neutrinos? TXS 0506+056 (2018), NGC 1068 (2022), the Galactic plane (2023) and the event KM3-230213A at about 220 PeV (2025). 5 Gamma rays: what makes the TeV sky? Fermi, Cherenkov telescopes and LHAASO, and the test that tells hadronic from leptonic emission. 6 Gravitational-wave alerts: how fast can a detection reach a telescope? Low-latency searches, sky maps and the fourth observing run (24 May 2023 to 18 November 2025), with detectors and waveforms recalled from R5. 7 GW170817: what did one neutron star merger teach? The delay of about 1.7 s to the gamma-ray burst, the kilonova (A16), the r-process elements (A18), the speed of gravity (R8) and the equation of state (A16). 8 Sirens and the Hubble constant: can sirens settle the tension? The siren measurement of 2017, dark sirens and the Hubble tension of A14. 9 Joint statistics: how do you combine messengers? Significance of a coincidence in time and sky, the look-elsewhere effect, stacking and joint Bayesian inference. 10 Black hole mergers as laboratories: what did the fourth run add? GW231123 with a total mass of 190 to 265 solar masses, GW250114 with a test of the area theorem, and the GWTC-5.0 catalogue (2026). 11 The next decade: which instruments will see more? IceCube-Gen2, the completion of KM3NeT, LISA (adopted by ESA in January 2024), the next LIGO-Virgo-KAGRA runs and the Einstein Telescope and Cosmic Explorer proposals.

**Experiments.** The volume uses open data from each messenger: gravitational-wave strain and event data from GWOSC, including GW170817 and the events of the fourth run; the public IceCube data releases (event lists for point-source searches and the realtime alerts distributed through NASA's General Coordinates Network); Fermi GBM and LAT data from the Fermi Science Support Center; the open data of the Pierre Auger Observatory. The historic results that the volume redoes or reads: GW170817 and GRB 170817A (2017), with a chance coincidence probability of order 10⁻⁸; IceCube-170922A and TXS 0506+056 (Science, 2018); the neutrino excess from NGC 1068 (Science, 2022); neutrinos from the Galactic plane (Science, 2023), found with a machine-learning event selection (X6); KM3-230213A (Nature 638, 376, 2025).

**Simulations.** `coinc`: the chance coincidence of a gravitational-wave event and a gamma-ray burst in time and sky; check: the probability for GW170817 and GRB 170817A has the published order of magnitude. `cgrav`: the bound on the speed of gravity from the arrival delay; check: with a distance of about 40 Mpc and a delay of about 1.7 s, the fractional difference between the speeds of gravity and light is bounded at the order of 10⁻¹⁵, as published. `siren`: the Hubble constant from the distance of GW170817 and the recession velocity of its host galaxy NGC 4993; check: the posterior peaks near 70 km/s/Mpc with the broad, asymmetric shape of the 2017 result. `ptsource`: an unbinned likelihood search for point sources in IceCube public data; check: the search recovers injected sources at the expected rate, and it finds a local excess at the position of TXS 0506+056. `gzk`: the propagation of cosmic-ray protons through the cosmic microwave background; check: the energy-loss length falls steeply above about 5 × 10¹⁹ eV, which gives the cutoff.

**Recent research.** The fourth observing run of LIGO, Virgo and KAGRA ran from 24 May 2023 to 18 November 2025. It gave GW231123, the most massive binary black hole merger found so far, with a total mass of 190 to 265 solar masses, and GW250114, the loudest event so far, which tested Hawking's area theorem. The GWTC-5.0 catalogue was published in 2026. KM3NeT reported the neutrino event KM3-230213A with an energy of about 220 PeV (Nature, 2025); its relation to the absence of such events in IceCube data is under study. IceCube found neutrinos from NGC 1068 (2022) and from the Galactic plane (2023). The 2026 Nobel Prize in Physics went to Francis Halzen alone (announced 6 October 2026), "for decisive contributions to the IceCube Neutrino Observatory and the discovery of high-energy neutrinos of astrophysical origin". ESA adopted LISA in January 2024.

**Sources.** Spurio, *Probes of Multimessenger Astrophysics* (2nd edition, 2018); Gaisser, Engel and Resconi, *Cosmic Rays and Particle Physics* (2nd edition, 2016); Maggiore, *Gravitational Waves, Volume 2: Astrophysics and Cosmology* (2018); Halzen and Klein, *IceCube: An Instrument for Neutrino Astronomy* (Review of Scientific Instruments, 2010).

**Lean.** Little support. Physlib has FLRW cosmology with distances and density parameters (`Physlib/Cosmology/FLRW`). Lean boxes check the low-redshift luminosity distance used by sirens, the algebra of the speed-of-gravity bound with its units, and the Poisson probabilities of chance coincidence. Detector physics and the data analysis have no formal support.

**Links.** Uses math3:P7 Mathematical Statistics, math3:C13 Monte Carlo Methods and math3:N8 Fourier Analysis. Opens no other volume; it connects to X5 The Dark Sector across Physics and X9 Open Problems of Physics in 2026.

### X5 The Dark Sector across Physics

```yaml
code: X5
title: The Dark Sector across Physics
slug: the-dark-sector-across-physics
shelf: X
level: research
prereqs: [A13, H12, Q12]
math3: []
pages: 420
physh: ["Particles & Fields", "Gravitation, Cosmology & Astrophysics", "Atomic, Molecular & Optical"]
status: planned
state: 2026-12
```

**Why read it.** Dark matter and dark energy make up most of the energy of the universe, and their nature is unknown. The searches are spread over many shelves: astrophysics and cosmology (A13, A14), particle physics (H11, H12), precision measurement (Q12, H19). You learn to read them as one map, with the mass of the dark particle or field on one axis and its coupling on the other, and with each experiment as a region on the map. You learn which regions are closed in 2026, where the neutrino fog lies, and what the DESI results mean for dark energy.

**Milestone.** One map of dark matter searches by mass, from ultralight fields near 10⁻²² eV to primordial black holes, that puts atomic clocks, haloscopes, direct detection, colliders, beam dumps and astrophysical limits on the same axes; and the DESI DR2 result (2025), which prefers evolving dark energy at 2.8 to 4.2 standard deviations depending on the supernova sample, read as a question about the dark sector.

**Chapters.** 1 The evidence: what do you know about the dark sector? Rotation curves, lensing, the CMB and structure formation recalled from A3, A11, A12 and A13, and the accelerating expansion recalled from A14. 2 The mass map: why is the allowed mass range so wide? The bound from small-scale structure at the light end, microlensing at the heavy end, and the classes of candidates between them. 3 Portals: how can a dark sector talk to ordinary matter? Vector, Higgs, neutrino and axion portals (H12), and the relic abundance (A10). 4 WIMPs after LZ: what is left? The LZ result with 417 live days (December 2025), XENONnT and PandaX-4T, and the neutrino fog with the first significant boron-8 CEvNS signal (A13, H8). 5 Light dark matter: how do you detect a particle lighter than a proton? Electron recoils, low-threshold detectors and searches at beam dumps and fixed targets such as NA64. 6 Axions and axion-like particles: how do you find a field? Haloscopes (A13), helioscopes such as CAST and the planned IAXO, light shining through a wall (ALPS II) and limits from stars. 7 Ultralight dark matter: can a clock see dark matter? Oscillating fundamental constants, comparisons of optical clocks (Q12), atom interferometers and the thorium-229 nuclear transition as a probe of a varying fine-structure constant. 8 Colliders: what does missing energy say? Searches for dark matter with a jet or a photon, invisible decays of the Higgs boson (H11), long-lived particles and FASER. 9 Astrophysical tests: what do clusters, stars and black holes say? Self-interaction from colliding clusters, small-scale structure and fuzzy dark matter, stellar cooling, black hole superradiance (R4) and microlensing limits on primordial black holes. 10 Dark energy: is it a constant? The cosmological constant problem (A14), quintessence, DESI DR2 (2025) and what Euclid and the Rubin Observatory will add. 11 The map in 2026: which regions are closed and which are open? A synthesis by mass and coupling, with the experiments of the next decade.

**Experiments.** The published limits of LZ, XENONnT and PandaX-4T (direct detection), ADMX and other haloscopes, CAST and ALPS II, NA64 and FASER, and the invisible-Higgs searches of ATLAS and CMS (HEPData). The AxionLimits repository on GitHub collects the published axion and dark-photon limits in machine-readable form, and the volume uses it for the map. Cosmological data: DESI public data releases, the Planck Legacy Archive, and the Euclid and Rubin data releases as they come. Clock comparison data come from the published papers of Q12. The LZ result of 8 December 2025 (417 live days, no WIMP signal, the first significant boron-8 CEvNS signal in a dark matter detector) is the main direct-detection result of the volume.

**Simulations.** `recoil`: the nuclear recoil spectrum of WIMPs in the standard halo model (A13); check: the spectrum falls exponentially with recoil energy, and the annual modulation peaks near 2 June. `fog`: the recoil spectrum of boron-8 solar neutrinos through CEvNS on xenon; check: the spectrum mimics that of a WIMP with a mass of about 6 GeV. `clockdm`: an oscillating fine-structure constant from an ultralight scalar field; check: the signal frequency equals mc²/h, and the coherence time is about 10⁶ oscillations for a velocity dispersion of 10⁻³ c. `haloscope`: the conversion power of axions in a microwave cavity; check: the power scales with B²VQ and the coupling squared, and the scan rate follows from the radiometer equation. `w0wa`: a fit of the w₀wₐ model to mock BAO distances; check: the fit recovers injected parameters, and the program plots the DESI DR2 region.

**Recent research.** LZ reported on 8 December 2025 its result from 417 live days: no WIMP signal, the strongest limits over much of the WIMP mass range, and the first significant detection of boron-8 solar neutrinos through CEvNS in a dark matter detector. This marks the start of the neutrino fog for xenon detectors. DESI DR2 (arXiv:2503.14738, March 2025) prefers evolving dark energy at 2.8 to 4.2 standard deviations, depending on the supernova sample; this is below the five-standard-deviation convention, and the volume treats it as a hint with evidence. The thorium-229 nuclear transition was excited with lasers in 2024 (home in Q12 and H18), and it is very sensitive to a change of the fine-structure constant. The final muon g-2 result agrees with the 2025 Standard Model prediction (H19), which removes the motivation of some light dark-sector models.

**Sources.** Bertone and Hooper, *History of Dark Matter* (Reviews of Modern Physics, 2018); Profumo, *An Introduction to Particle Dark Matter* (2017); Marsh, *Axion Cosmology* (Physics Reports, 2016); Safronova and others, *Search for New Physics with Atoms and Molecules* (Reviews of Modern Physics, 2018).

**Lean.** Little support. Physlib has FLRW cosmology with density parameters, the Friedmann solutions and de Sitter space (`Physlib/Cosmology/FLRW`). Lean boxes check that the density parameters sum to one in a flat universe, that w = −1 gives de Sitter expansion, and the conversion from the mass of a field to its oscillation frequency with units. Detector physics and the limits themselves have no formal support.

**Links.** Uses math3:P7 Mathematical Statistics, math3:C13 Monte Carlo Methods and math3:N23 Special Functions, Asymptotics and Approximation. Opens no other volume; it connects to X9 Open Problems of Physics in 2026.

### X6 Machine Learning and Physics

```yaml
code: X6
title: Machine Learning and Physics
slug: machine-learning-and-physics
shelf: X
level: research
prereqs: [T11, C14]
math3: [math3:C12]
pages: 380
physh: ["Interdisciplinary Physics", "Statistical Physics & Thermodynamics", "Particles & Fields", "Condensed Matter, Materials & Applied Physics"]
status: planned
state: 2026-12
```

**Why read it.** Machine learning is now part of how physics is done, and ideas from physics shaped machine learning. F12 teaches the methods and T11 gives the statistical physics of learning. This volume asks a research question: which machine-learning results changed what physicists know, and how were they checked? You learn to read a machine-learning claim in physics as a referee would: what the baseline was, how the uncertainty was found, whether the result held outside the training data, and whether someone else confirmed it.

**Milestone.** An audit of published machine-learning results in physics, from the weakly supervised resonance search of ATLAS (2020) to neural quantum states and learned weather forecasts, each scored with the same checklist: baseline, calibration, systematic uncertainty, test outside the training distribution and independent confirmation.

**Chapters.** 1 Two directions: what does physics give machine learning, and what does machine learning give physics? Hopfield networks and Boltzmann machines (T11), the 2024 Nobel Prize in Physics to Hopfield and Hinton, and the tools of F12. 2 Uncertainty: when can you trust a network? Calibration, systematic uncertainties as nuisance parameters and the shift between training and real data. 3 Collider physics: what did machine learning change at the LHC? Jet tagging and its comparison on a common data set (Kasieczka and others, 2019), flavour tagging, triggers, and the weakly supervised search of ATLAS (2020) that followed the LHC Olympics. 4 Inference without likelihoods: how do you fit a simulator? Simulation-based inference (F12) in cosmology and gravitational-wave astronomy, with tests of coverage. 5 Quantum many-body states: can networks compete with tensor networks? Neural quantum states (Carleo and Troyer, 2017) against DMRG and quantum Monte Carlo benchmarks (C14). 6 Materials: what did machine learning discover? Machine-learned interatomic potentials and claims of AI materials discovery (C9), and how such claims were checked. 7 Weather and climate: can a network forecast? GraphCast (2023) and other learned models against physics-based forecasts (B11), and their limits outside the climate of the training data. 8 Sampling: can flows beat Markov chains? Normalizing flows for lattice field theory (F12, H10) and the problem of scaling to large lattices. 9 Discovery of laws: can a machine find an equation? Symbolic regression (F12) and the tests of rediscovered laws. 10 Large models and proof: what can they do for physics? Language models as assistants, models trained on physics data, and proofs checked in Lean (../43-lean.md). 11 The checklist: what should you ask of a machine-learning claim? The audit of the milestone, with successes and failures.

**Experiments.** The volume uses public data sets: CERN Open Data; the LHC Olympics 2020 data sets and the top-tagging reference data set (both on Zenodo); the Materials Project; the ERA5 reanalysis of the Copernicus Climate Change Service; GWOSC for gravitational waves. The published results that it audits: the ATLAS weakly supervised dijet resonance search (Physical Review Letters 125, 131801, 2020); the IceCube observation of neutrinos from the Galactic plane (Science, 2023), which used a deep-learning event selection; neural quantum states (Science, 2017); GraphCast (Science, 2023).

**Simulations.** `toptag`: a small network on jet images from the public top-tagging data set; check: at equal signal efficiency it rejects more background than a cut on N-subjettiness, and its calibration curve is computed on held-out data. `cwola`: classification without labels on a toy dijet resonance; check: it finds an injected signal, and on background-only data the p-values are uniform. `nqs`: a restricted Boltzmann machine wavefunction for the transverse-field Ising chain; check: the ground-state energy matches exact diagonalization to a relative error below 10⁻³ for 16 sites. `sbi`: neural posterior estimation for a toy simulator; check: the ranks of simulation-based calibration are uniform. `flowlattice`: a normalizing-flow sampler for two-dimensional φ⁴ theory with reweighting; check: observables agree with hybrid Monte Carlo within errors, and the effective sample size falls as the lattice grows.

**Recent research.** Hopfield and Hinton received the 2024 Nobel Prize in Physics for foundational work on artificial neural networks, and the 2024 Nobel Prize in Chemistry went in part to Hassabis and Jumper for AlphaFold. ATLAS published the first weakly supervised resonance search at the LHC (2020). IceCube used a deep-learning selection to observe neutrinos from the Galactic plane (2023). GraphCast (2023) matched or beat a leading physics-based forecast on many measures over ten days. AlphaProof (2024) reached the silver-medal standard on the problems of the 2024 International Mathematical Olympiad, with its proofs checked in Lean. The open question for physics is validation: how to quote a systematic uncertainty for a network, and how to test a result outside the training data.

**Sources.** Carleo and others, *Machine Learning and the Physical Sciences* (Reviews of Modern Physics, 2019); Mehta and others, *A High-Bias, Low-Variance Introduction to Machine Learning for Physicists* (Physics Reports, 2019); Cranmer, Brehmer and Louppe, *The Frontier of Simulation-Based Inference* (PNAS, 2020); Kasieczka and others, *The LHC Olympics 2020* (Reports on Progress in Physics, 2021).

**Lean.** Little support. Physlib has no machine learning; Mathlib has the probability and linear algebra under it. Lean boxes check the energy of the restricted Boltzmann machine wavefunction as an algebraic identity and the calibration identities of chapter 2. Chapter 10 treats Lean as a checker of proofs that machines produce, which is a use of Lean, not a formal statement of machine learning.

**Links.** Uses math3:C12 Mathematics of Machine Learning, math3:P7 Mathematical Statistics and math3:C13 Monte Carlo Methods. Opens no other volume; it connects to X9 Open Problems of Physics in 2026.

### X7 Quantum Materials for Quantum Technology

```yaml
code: X7
title: Quantum Materials for Quantum Technology
slug: quantum-materials-for-quantum-technology
shelf: X
level: research
prereqs: [Q13, C12]
math3: []
pages: 380
physh: ["Condensed Matter, Materials & Applied Physics", "Quantum Information, Science & Technology"]
status: planned
state: 2026-12
```

**Why read it.** Qubits are made of materials, and the materials set the limits of coherence. New quantum materials, such as topological superconductors and moiré crystals with fractional Chern insulator states, promise qubits that topology protects. You learn the chain from a material property to a figure of merit of a qubit, you compare the material limits of each qubit platform, and you learn the state of the evidence for topological qubits at the end of 2026 and how to judge such a claim.

**Milestone.** A chain from material to qubit worked out for the transmon, from two-level defects in amorphous oxides and from quasiparticles to the measured energy relaxation time and the error rates that let a surface code run below threshold (Willow, December 2024), set beside the open status of topological qubits in 2026.

**Chapters.** 1 From material to qubit: which material properties limit a qubit? Loss tangents, two-level defects, quasiparticles and phonons, recalled from Q13. 2 Superconductors for circuits: why aluminium, niobium and tantalum? The gap, the surface oxides and their treatment, and transmons with tantalum films (2021). 3 Josephson junctions as materials: what sets the quality of a junction? Oxide barriers and their aging, and gate-tunable junctions in semiconductors and graphene. 4 Semiconductors for spin qubits: why purify silicon? Nuclear spins, valley splitting, charge noise and fabrication in industrial plants. 5 Defects as qubits: what makes a good colour centre? Nitrogen-vacancy centres in diamond, defects in silicon carbide and rare-earth ions for quantum memories (sensing is in Q12). 6 Topological superconductivity: how would a material protect a qubit? The Kitaev chain (C10), proximitized nanowires and the topological gap protocol (C8). 7 The Majorana evidence: what does a claim need? The Microsoft paper in Nature (February 2025) with its editorial note, the Matters Arising by Legg (June 2026) and the absence of a peer-reviewed topological qubit. 8 Moiré and two-dimensional materials: can flat bands host qubits? Fractional Chern insulators in twisted MoTe₂ (2023) and rhombohedral pentalayer graphene (2024) recalled from C12, candidates for non-Abelian states and proposals for anyon qubits. 9 Claims and retractions: how do you judge a material claim? Lessons from LK-99 (2023) and the hydride retractions (C7), and from early conductance peaks taken as Majorana modes. 10 Roadmap: which materials problems block scaling? Materials for wiring, packaging and cryogenics, and the 2025 Nobel Prize in Physics to Clarke, Devoret and Martinis for the macroscopic quantum effects at the root of circuit qubits.

**Experiments.** The volume compares published coherence data by material and platform. Public data: the calibration data (coherence times and gate errors) that cloud quantum computing providers publish for their processors, and the Materials Project for material properties. The historic experiments: the surface code below threshold on Willow (Nature, December 2024; home in Q10); the transmons with tantalum films (2021); the observations of fractional Chern insulators in MoTe₂ (Cai and others, and Park and others, Nature, 2023) and of the fractional quantum anomalous Hall effect in pentalayer graphene (Lu and others, Nature, 2024); the Microsoft paper on interferometric parity measurement (Nature, February 2025), which carries the editorial note that it is not evidence for Majorana zero modes; the comment of Legg (Nature, 24 June 2026).

**Simulations.** `tls`: the loss of a resonator from an ensemble of two-level defects; check: the loss tangent follows tanh(ħω/2k_BT)/√(1 + P/P_c) in temperature and power. `transmon`: the spectrum of the transmon Hamiltonian in the charge basis; check: the charge dispersion falls exponentially with √(8E_J/E_C) (transmon home: Q13). `qp`: energy relaxation from non-equilibrium quasiparticles; check: the relaxation rate grows in proportion to the quasiparticle density. `kitaev`: the Kitaev chain and a nanowire model with a smooth potential; check: the topological phase has zero modes at both ends, and a smooth potential gives trivial Andreev states with a zero-bias peak, which is the false positive of chapter 9. `fci`: exact diagonalization of a small flat Chern band at filling 1/3; check: the ground state is threefold degenerate on a torus, and the degeneracy is stable as the flux threads the torus.

**Recent research.** Google reported a surface code below threshold on the Willow processor (Nature, December 2024). Clarke, Devoret and Martinis received the 2025 Nobel Prize in Physics for macroscopic quantum tunnelling and energy quantization in an electric circuit (home in Q7). Microsoft's Majorana 1 announcement and its Nature paper (February 2025) were disputed: the paper carries an editorial note that it does not show Majorana zero modes, Legg's Matters Arising appeared in Nature on 24 June 2026 with a reply, and no peer-reviewed topological qubit exists at the end of 2026. Fractional Chern insulators were observed in twisted MoTe₂ (2023) and in rhombohedral pentalayer graphene (2024), which opened new material candidates for anyons. LK-99 was refuted within weeks in 2023 (C7).

**Sources.** Krantz and others, *A Quantum Engineer's Guide to Superconducting Qubits* (Applied Physics Reviews, 2019); de Leon and others, *Materials Challenges and Opportunities for Quantum Computing Hardware* (Science, 2021); Nayak, Simon, Stern, Freedman and Das Sarma, *Non-Abelian Anyons and Topological Quantum Computation* (Reviews of Modern Physics, 2008); Das Sarma, Freedman and Nayak, *Majorana Zero Modes and Topological Quantum Computation* (npj Quantum Information, 2015).

**Lean.** Little support. Physlib has qubits (`Physlib/QuantumMechanics`), the start of topology for matter (`Physlib/CondensedMatter/Topology`) and, in its development part, Bloch states and crystals (`PhyslibAlpha/CondensedMatter`); the QuantumInfo library in the Physlib repository has channels. Lean boxes check the Majorana operator algebra of a short Kitaev chain with Mathlib matrices and the units of the loss formulas. Materials science and device physics have no formal support.

**Links.** Uses math3:A1 Linear Algebra, math3:P4 Stochastic Processes and math3:N12 Spectral Theory. Opens no other volume; it connects to X8 Topology across Physics and X9 Open Problems of Physics in 2026.

### X8 Topology across Physics

```yaml
code: X8
title: Topology across Physics
slug: topology-across-physics
shelf: X
level: research
prereqs: [C10, E12, H16]
math3: [math3:G5]
pages: 400
physh: ["Condensed Matter, Materials & Applied Physics", "Atomic, Molecular & Optical", "Particles & Fields", "Fluid Dynamics"]
status: planned
state: 2026-12
```

**Why read it.** The same integers appear in electrons, light, sound, fluids and quantum fields. A Chern number counts the edge states of a quantum Hall sample, the one-way modes of a photonic crystal and the waves trapped at the equator of the ocean, and an anomaly in a field theory forces states on its boundary. You learn the common principle, the bulk-boundary correspondence, and you see it work in each setting. You also learn what topology protects and what it does not, which is the question behind many disputed claims.

**Milestone.** The bulk-boundary correspondence computed and checked in four settings: electrons (the Chern number and the quantized Hall conductance, recalled from C10), light (one-way edge modes in a gyromagnetic photonic crystal, Wang, Chong, Joannopoulos and Soljačić, 2009), fluids (the equatorial Kelvin and Yanai waves as topological modes, Delplace, Marston and Venaille, 2017) and fields (anomaly inflow from a bulk to its boundary, Callan and Harvey, 1985).

**Chapters.** 1 Integers in physics: why do some quantities not change under smooth deformation? Winding numbers, the Berry phase and the Chern number, recalled from C10 and F9. 2 Bulk-boundary correspondence: why does an integer in the bulk force states at the edge? Index arguments, spectral flow and the Jackiw-Rebbi zero mode (1976). 3 Electrons: what does topology protect in a crystal? A short recall of the quantum Hall effect, topological insulators and the tenfold classification (C10, F9), and what disorder and interactions do to them. 4 Light: can a photon travel only one way? The proposal of Haldane and Raghu (2008), the microwave experiment of 2009 and photonic topological insulators (E12). 5 Sound and mechanics: can a lattice of springs be topological? Topological mechanics recalled from M7, acoustic edge modes and the mechanical analogue of the Chern number. 6 Cold atoms: how do you measure a Chern number with atoms? The Haldane model in shaken optical lattices (Jotzu and others, 2014) and Thouless pumps (Q14). 7 Fluids and geophysics: why are equatorial waves topological? Shallow-water waves on the rotating Earth, the Chern number of the f-plane problem and analogues in plasmas. 8 Gain, loss and driving: what changes for non-Hermitian and periodically driven systems? The non-Hermitian skin effect, exceptional points and anomalous Floquet edge modes. 9 Topological defects: what do vortices, disclinations and cosmic strings share? The homotopy classification recalled from F9, defects in liquid crystals and superfluids, cosmic strings (A10), and the Kibble-Zurek mechanism, which predicts the density of defects after a quench through a phase transition. 10 Fields: what is anomaly inflow? Callan and Harvey (1985), symmetry-protected phases as invertible field theories and generalized symmetries (H16). 11 The limits of protection: what does topology not protect? Finite size, disorder, interactions and loss, and claims that took trivial modes for topological ones (C8, X7).

**Experiments.** The quantized Hall resistance, which fixes the von Klitzing constant in the SI since 2019 and is used by national metrology institutes; the microwave experiment of 2009 on one-way edge modes (Nature); the Haldane model with cold atoms (Jotzu and others, Nature, 2014); the topological insulator laser (Bandres and others, Science, 2018); topological mechanical metamaterials (M7). Open data for chapter 7: the equatorial Pacific buoy array of NOAA (TAO/TRITON) and the ERA5 reanalysis, in which equatorial Kelvin and Yanai waves are seen.

**Simulations.** `ribbon`: the spectrum of the Haldane model on a ribbon, with the Chern number from the `chern` program of C10; check: the number of chiral edge modes on one edge equals the Chern number in every phase. `kz`: a one-dimensional Ising chain quenched through its critical point at different rates; check: the density of kinks falls as a power of the quench time with the Kibble-Zurek exponent ν/(1 + zν) = 1/2. `resonators`: a lattice of coupled ring resonators with synthetic flux; check: light on the edge goes around a defect with no backscattering, while light in a trivial lattice scatters back. `shallow`: the rotating shallow-water equations on an equatorial beta plane; check: two modes cross the frequency gap, the Kelvin and Yanai waves, as the Chern number of the f-plane problem predicts. `skin`: the Hatano-Nelson chain; check: with open boundaries all eigenstates pile up at one end, and with periodic boundaries the spectrum winds in the complex plane.

**Recent research.** Topological quantum chemistry (Bradlyn and others, Nature, 2017) and catalogues of topological materials (Nature, 2019) showed that many known materials are topological (home in C10). Topological photonics produced a topological insulator laser (2018) and devices on silicon chips (E12). The equatorial waves of the Earth were identified as topological edge modes (2017), which brought the bulk-boundary correspondence into geophysics. Fractional Chern insulators without a magnetic field were observed in moiré materials in 2023 and 2024 (C12). In field theory, generalized and non-invertible symmetries (H16) extended anomaly inflow to new kinds of symmetry. Non-Hermitian topology became an active field, and its skin effect was observed in several platforms.

**Sources.** Bernevig and Hughes, *Topological Insulators and Topological Superconductors* (2013); Asbóth, Oroszlány and Pályi, *A Short Course on Topological Insulators* (2016); Ozawa and others, *Topological Photonics* (Reviews of Modern Physics, 2019); Witten, *Fermion Path Integrals and Topological Phases* (Reviews of Modern Physics, 2016).

**Lean.** Partial support for the mathematics. Physlib has the start of topology for matter (`Physlib/CondensedMatter/Topology/Basic.lean`), and Mathlib has fundamental groups, covering maps and the winding of a loop around a point. Lean boxes state the winding number of the SSH model as the winding of a loop in the punctured plane, and they check that the gap closes when the winding number changes. Chern numbers of bands, the tenfold classification and anomaly inflow have no formal statement in Physlib.

**Links.** Uses math3:G5 Algebraic Topology, math3:G11 Characteristic Classes and math3:A1 Linear Algebra. Opens no other volume; it connects to X9 Open Problems of Physics in 2026.

### X9 Open Problems of Physics in 2026

```yaml
code: X9
title: Open Problems of Physics in 2026
slug: open-problems-of-physics-in-2026
shelf: X
level: research
prereqs: [A14, C11, H12, Q15]
math3: []
pages: 400
physh: ["General Physics", "Particles & Fields", "Gravitation, Cosmology & Astrophysics", "Condensed Matter, Materials & Applied Physics", "Quantum Information, Science & Technology"]
status: planned
state: 2026-12
```

**Why read it.** This is the capstone of Physics 3.0. Every shelf ends at open questions, and this volume collects them in one place. For each problem you get its status in December 2026, the volume that is its home, and the experiments that may settle it. You learn to tell an open problem from a tension, a hint and a claim, and to read significance, systematic errors and replication in the same way across fields. When you finish, you can choose a problem, find the volumes that lead to it, and read the current literature on it.

**Milestone.** A table of 41 open problems across physics, each with its status in December 2026, its home volume and the experiments that may settle it, with one scale of evidence for all fields: a hint (below 3 standard deviations), evidence (3 to 5 standard deviations) and an observation (5 standard deviations or more, confirmed by an independent experiment).

**Chapters.** 1 What counts as open? Problems, puzzles, tensions and anomalies, the five-standard-deviation convention (H6) and replication. 2 Particles and fields: what lies beyond the Standard Model? Neutrino mass, strong CP, the hierarchy problem, flavour, the W mass and the closure of muon g-2 (H4, H8, H12, H19). 3 The cosmos: what is the dark sector? Dark matter, dark energy after DESI, the Hubble tension, inflation and the lithium problem (A10, A13, A14, X5). 4 Gravity: what is quantum gravity? The information problem, singularities and testable predictions (R6, X1, X2, X3). 5 Matter: what is still unexplained in condensed matter? High-temperature superconductivity, strange metals, spin liquids, the glass transition and topological qubits (C11, C13, C16, X7). 6 Quantum foundations and technology: what limits quantum technology, and what is a measurement? The measurement problem, gravity-induced entanglement, fault tolerance at scale and useful quantum advantage (Q10, Q11, Q15). 7 Nuclei and hadrons: what is unknown about strongly interacting matter? The spin of the proton, confinement and the mass gap, the neutron lifetime and the equation of state of dense matter (H3, H10, H18, H19, A16). 8 Complex systems: what is unsolved in turbulence and climate? The regularity of the Navier-Stokes equations, turbulence closure and climate sensitivity (M11, B6, B11). 9 Problems of method: which problems are about how physics is done? The sign problem, lattice QCD at finite density, reproducibility and the validation of machine learning (C14, H10, X6). 10 The experiments of the next decade: which experiments may settle the most problems? The HL-LHC, DUNE, Hyper-Kamiokande and JUNO, the next dark matter detectors, CMB experiments, Euclid and the Rubin Observatory, LISA and the third-generation gravitational-wave detectors, the Electron-Ion Collider and nuclear clocks.

**Experiments.** This volume adds no new data source. It uses the data of the home volumes and the summary tables of the Particle Data Group, the Planck Legacy Archive, the DESI public releases, GWOSC, HEPData and the published results named in the table below. Each row names the experiments that may settle the problem; some of them are planned and have no data yet.

**Simulations.** `evidence`: the conversion between p-values and standard deviations, and the look-elsewhere effect; check: 5 standard deviations correspond to a one-sided p-value of about 2.9 × 10⁻⁷, and a trials factor of 100 turns a local 4 standard deviations into a global value near 2.6. `combine`: the combination of independent measurements with a scale factor in the style of the Particle Data Group; check: for the neutron lifetime the beam and bottle values give a scale factor well above 1. `tension`: a measure of the tension between two posteriors in more than one dimension; check: for two Gaussian posteriors it reduces to the difference over the combined error. `forecast`: the time an experiment needs to reach a given significance when signal and background grow with exposure; check: the significance grows as the square root of exposure in the background-dominated case.

**Recent research.** The table gives the status of each problem in December 2026. The statuses come from the home volumes, which give the sources. A problem leaves the table when an observation settles it; the volume lists the problems that left in recent years, such as the existence of gravitational waves (2016), the Higgs boson (2012) and the muon g-2 discrepancy, which the 2025 theory update brought into agreement with experiment.

| Problem | Status December 2026 | Home volume | Experiments that may settle it |
| --- | --- | --- | --- |
| Nature of dark matter | No detection; LZ (December 2025) excluded much of the WIMP range and reached the neutrino fog | A13, X5 | Xenon and argon detectors of the next generation (proposed), haloscopes, FASER, clock searches |
| Nature of dark energy | Λ fits most data; DESI DR2 (2025) prefers evolving dark energy at 2.8 to 4.2 standard deviations | A14, X5 | DESI full survey, Euclid, Rubin Observatory |
| Hubble tension | Distance ladder 73.0 ± 1.0 against CMB 67.4 ± 0.5 km/s/Mpc; unresolved | A14 | JWST distance ladder, standard sirens (X4), DESI |
| Cosmological constant problem | No accepted solution | A14 | None known; a problem of theory |
| Inflation | Consistent with data; primordial B modes not detected | A10, A11 | Simons Observatory, BICEP/Keck, LiteBIRD (planned) |
| Baryon asymmetry | No confirmed mechanism; CP violation in baryons observed (LHCb, 2025), but the Standard Model amount is too small | A10, H12 | DUNE and Hyper-Kamiokande (leptonic CP), EDM searches |
| Lithium problem | Big-bang nucleosynthesis predicts about three times the lithium-7 seen in old stars | A10 | Stellar models, nuclear rates, observations of old stars |
| Small-scale and early structure | JWST finds more bright early galaxies than many models predicted, and compact red sources of unknown nature | A15 | JWST spectroscopy |
| Neutrino mass ordering | Unknown | H8 | JUNO, DUNE, Hyper-Kamiokande |
| Absolute neutrino mass | KATRIN: below 0.45 eV (90% confidence); cosmology gives tighter but model-dependent bounds | H8 | KATRIN final data, Project 8, DESI and CMB |
| Dirac or Majorana neutrinos | No neutrinoless double beta decay seen | H8, H5 | LEGEND, nEXO, CUPID, KamLAND-Zen |
| Leptonic CP violation | Hints only; joint T2K and NOvA analysis (Nature, 2025) | H8 | DUNE, Hyper-Kamiokande |
| Sterile neutrinos | Anomalies remain; MicroBooNE (Nature, 2025) disfavours a light sterile neutrino as their explanation | H8 | Short-baseline programme at Fermilab |
| Strong CP problem | θ below about 10⁻¹⁰ from the neutron EDM; no axion found | H3, H12 | n2EDM, haloscopes |
| Hierarchy problem | No new particles at the LHC up to 2026 | H12 | HL-LHC, a future collider (proposed) |
| Higgs self-coupling | κ_λ between about −0.7 and 6.1 at 95% confidence | H11 | HL-LHC, a Higgs factory |
| Flavour puzzle | No theory of the masses and mixings | H9, H12 | LHCb Upgrade II, Belle II |
| W boson mass | CDF (2022) disagrees with ATLAS, CMS and the electroweak fit | H4 | HL-LHC, FCC-ee |
| Muon g-2 | Experiment (2025) agrees with the 2025 prediction; the conflict among e⁺e⁻ data (CMD-3) is open | H19, H10 | MUonE, new e⁺e⁻ data, J-PARC g-2 |
| Fine-structure constant | Caesium and rubidium values disagree | H19 | New atom interferometry, electron g-2 |
| Neutron lifetime | Beam method 887.7 s against bottles 877.75 s | H19 | New beam and bottle experiments |
| Cabibbo angle anomaly | First-row CKM unitarity fails at a few standard deviations, depending on radiative corrections | H19 | Superallowed decays, neutron decay, kaon decays |
| Proton spin | Gluon and orbital parts not fully measured | H10 | Electron-Ion Collider (planned) |
| Confinement and the mass gap | Millennium Prize problem; strong lattice evidence, no proof | H3, H10 | Theory and lattice |
| Structure of exotic hadrons | Many tetraquark and pentaquark states; compact or molecular is debated | H10 | LHCb, Belle II, BESIII |
| Dense matter equation of state | Constrained by NICER and GW170817; phase transitions open | A16, H18 | NICER, later LIGO-Virgo-KAGRA runs, FRIB |
| Limits of nuclear existence | Neutron drip line known only for light elements | H18 | FRIB, FAIR, RIBF |
| Quantum gravity | No experiment has seen a quantum effect of gravity | X1 | Gamma-ray burst timing, tabletop entanglement tests |
| Black hole information | Islands reproduce the Page curve semiclassically; the mechanism is open | R6, X3 | None direct |
| Origin of the highest-energy cosmic rays | Sources unknown; dipole seen | X4 | AugerPrime, TA×4 |
| Sources of high-energy neutrinos | NGC 1068, TXS 0506+056, the Galactic plane; KM3-230213A at about 220 PeV unexplained | X4 | IceCube-Gen2, KM3NeT, Baikal-GVD |
| Mechanism of high-temperature superconductivity | Cuprates unresolved; nickelates add new data | C11 | ARPES, neutron scattering, numerics |
| Strange metals | Linear-in-temperature resistivity unexplained | C11, X2 | Transport, shot noise, ARPES |
| Quantum spin liquids in materials | No material accepted by all as a spin liquid | C13 | Neutron scattering, thermal transport |
| Glass transition | Thermodynamic or dynamic origin unresolved | C16, T7 | Simulation, colloids |
| Topological qubits | No peer-reviewed topological qubit by the end of 2026 | C8, Q13, X7 | Parity measurement and braiding experiments |
| Fault tolerance at scale | Surface code below threshold (2024); logical error rates far from the needs of useful algorithms | Q10, Q13 | Larger code distances, LDPC codes |
| Measurement problem | Interpretations agree on all predictions; collapse models are constrained | Q15 | Tests of collapse models, larger superpositions |
| Turbulence | Navier-Stokes regularity is a Millennium Prize problem; no closure from first principles | M11 | Direct simulation, laboratory turbulence |
| Climate sensitivity | IPCC AR6 likely range 2.5 to 4 °C | B6, B11 | Observations, palaeoclimate, models |

**Sources.** The Particle Data Group, *Review of Particle Physics* (2024); Weinberg, *Lectures on Quantum Mechanics* (2nd edition, 2015), for the measurement problem; IPCC, *Climate Change 2021: The Physical Science Basis* (2021).

**Lean.** Little support, by design: this volume states problems, and most of them have no formal statement. Lean boxes check the conversions of the evidence scale (p-values and standard deviations as monotone functions) and the combination rule for independent measurements. The other problems stay in informal language, and the volume says so for each.

**Links.** Uses math3:P7 Mathematical Statistics and math3:P2 Statistics. Opens no other volume; it ends the series.

## Coverage

The `physh` fields of shelf X cover ten APS PhySH disciplines. The table gives the volumes at each level; coverage.md has the full table across all shelves.

| PhySH discipline | Undergraduate | Graduate | Research |
| --- | --- | --- | --- |
| Gravitation, Cosmology & Astrophysics | | | X1, X2, X3, X4, X5, X9 |
| Particles & Fields | | | X1, X2, X4, X5, X6, X8, X9 |
| Condensed Matter, Materials & Applied Physics | | | X2, X3, X6, X7, X8, X9 |
| Quantum Information, Science & Technology | | | X3, X7, X9 |
| Atomic, Molecular & Optical | | | X5, X8 |
| Nuclear Physics | | | X2 |
| Statistical Physics & Thermodynamics | | | X6 |
| Interdisciplinary Physics | | | X6 |
| Fluid Dynamics | | | X8 |
| General Physics | | | X9 |

Shelf X is the main home of no discipline, because each of its volumes joins disciplines whose homes are on other shelves. It gives two thin disciplines the research volumes that coverage.md expects: Interdisciplinary Physics gets X6, next to B12 and B13, and General Physics gets X9, next to Q15. The other disciplines get a second research view here: gravitation through quantum gravity, holography and multi-messenger astronomy, condensed matter through topology and quantum materials, and quantum information through its links to gravity.

## Concept homes

Each concept below has its home on shelf X; other volumes recall it and link here. Concepts used here but homed elsewhere are linked, not re-homed: Hawking radiation, black hole entropy, the Page curve and islands (R6), the Unruh effect (R6), gravitational-wave detectors, waveforms, pulsar timing arrays and standard sirens (R5), the speed of gravity and other tests of general relativity (R8), string theory and black hole microstates (H17), conformal field theory (H14), generalized symmetries (H16), the quark-gluon plasma and η/s from data (H13), neutrino oscillations (H8), Cherenkov radiation (E5), kilonovae and neutron stars (A16), the r-process (A18), dark matter direct detection and haloscopes (A13), dark energy and the Hubble tension (A14), optical and nuclear clocks (Q12), gravity-induced entanglement (Q15), error-correcting codes and the surface code (Q10), transmons and hardware claims (Q13), the topological gap protocol (C8), the Chern number and topological phases (C10), moiré materials and fractional Chern insulators (C12), the measurement-induced transition and eigenstate thermalization (C15), neural quantum states (C14), machine-learning methods (F12), the statistical physics of learning (T11), machine-learned potentials (C9), topological mechanics (M7) and topological photonics (E12).

| Concept, law, effect or experiment | Home |
| --- | --- |
| Gravity as an effective field theory, quantum correction to the Newtonian potential | X1 |
| Loop quantum gravity, spin networks, area spectrum, loop quantum cosmology | X1 |
| Asymptotic safety | X1 |
| Causal dynamical triangulations, causal sets | X1 |
| Lorentz-violation limits from gamma-ray bursts | X1 (tests of general relativity: R8) |
| AdS/CFT correspondence and its dictionary | X2 |
| Ryu-Takayanagi formula and its covariant form | X2 (islands and the Page curve: R6) |
| η/s = 1/4π from black branes | X2 (value from data: H13) |
| Hawking-Page transition | X2 |
| Holographic superconductors, holographic models of strange metals | X2 (strange metals: C11) |
| Hayden-Preskill protocol, fast scrambling | X3 |
| Out-of-time-order correlators, the bound on chaos | X3 |
| SYK model | X3 |
| Holographic codes, bulk reconstruction as error correction | X3 (stabilizer codes: Q10) |
| Wormhole teleportation claim and its reanalysis | X3 |
| Multi-messenger alerts and joint analysis | X4 (detectors and sirens: R5) |
| Ultra-high-energy cosmic rays, Greisen-Zatsepin-Kuzmin cutoff | X4 |
| High-energy astrophysical neutrinos and their sources | X4 (neutrino physics: H8; Cherenkov radiation: E5) |
| GW170817 as a joint event | X4 (kilonova: A16; speed of gravity: R8) |
| Map of dark matter searches by mass and coupling | X5 (direct detection and haloscopes: A13) |
| Dark photons and portal models | X5 |
| Ultralight dark matter searches with clocks and sensors | X5 (clocks: Q12) |
| Beam-dump and fixed-target dark-sector searches | X5 |
| Audit of machine-learning results in physics | X6 (methods: F12; learning theory: T11) |
| Weakly supervised resonance searches at colliders | X6 (anomaly detection in general: F12) |
| Material limits on qubit coherence across platforms | X7 (transmon and hardware: Q13) |
| Standards of evidence for topological qubit claims | X7 (topological gap protocol: C8; hardware claims: Q13) |
| Bulk-boundary correspondence as one principle across physics | X8 (Chern number: C10; topological photonics: E12) |
| Topological equatorial waves | X8 |
| Non-Hermitian skin effect, Floquet topology | X8 |
| Anomaly inflow | X8 (generalized symmetries: H16) |
| Topological defects compared across physics (vortices, disclinations, cosmic strings) | X8 (homotopy classification: F9) |
| Kibble-Zurek mechanism | X8 |
| The table of open problems of 2026 | X9 |
| Scale of evidence across fields (hint, evidence, observation) | X9 (the 5σ convention in practice: H6) |

## Proposed changes

Applied to the catalogue on 2026-12-17: item 1. Items 2 to 4 need no change to the catalogue.

1. **math3 prerequisites for shelf X.** All nine volumes have `math3: []`, but the Links paragraphs name the mathematics that each volume uses. Proposal: X2 [N14], X3 [N14, P9], X6 [C12], X8 [G5]. These volumes use operator algebras, random matrices, the mathematics of machine learning and algebraic topology in their core chapters, not only as tools. The level rule must be checked for each addition with `catalogue.py check` before the change.
2. **Neural quantum states have two homes.** The concept homes of shelf F list "Neural quantum states" under F12, and those of shelf C list it under C14. X6 recalls both. Proposal: F12 homes the method and C14 homes its use and its benchmarks; the main session decides.
3. **Kibble-Zurek mechanism.** No shelf lists the Kibble-Zurek mechanism in its concept homes, so X8 homes it (chapter 9), because it joins cosmic strings and condensed matter. If T4 or C15 teaches it, the home should move there and X8 should recall it.
4. **X9 as a capstone with no prerequisite path from every shelf.** X9 has prereqs [A14, C11, H12, Q15], so its closure does not include M11, B6, B11, C13, C16, T7, A10, A15 or X1 to X8, which it names as homes in its table. The volume only states problems and links to their homes, so no change is needed; the main session may want to say so in paths.md.
