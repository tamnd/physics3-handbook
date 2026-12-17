# Shelf T: Thermal and statistical physics

Shelf T holds the physics of heat, of many particles and of chance: thermodynamics, statistical mechanics, kinetic theory, phase transitions, nonequilibrium physics, networks, and the research fields that grow from them, up to the thermodynamics of information and the statistical physics of learning. It starts in year 2 with T1 Thermal Physics, which builds the laws of thermodynamics from measurements with a kitchen scale, a thermometer probe and a microcontroller. T2 Statistical Mechanics in year 3 derives those laws from the counting of microstates and the Boltzmann factor. Four graduate volumes follow: T3 Kinetic Theory and Transport, T4 Phase Transitions and the Renormalization Group, T5 Nonequilibrium Statistical Physics and T6 Complex Systems and Networks. Five research volumes end the shelf: T7 Disordered Systems and Spin Glasses, T8 Exactly Solvable Models, T9 Stochastic Thermodynamics and the Physics of Information, T10 Active Matter and T11 Statistical Physics of Learning. The shelf takes its mechanics from M1 and M5, its quantum mechanics from Q2 and Q5, and its mathematics from Math 3.0 (math3:N2, math3:P1, math3:P4, math3:D3, math3:C19). It feeds almost every other shelf: T1 opens A2 and B2; T2 opens Q7, Q8, C1, C4, A8, B3 and B7; T3 opens E8 and H13; T4 opens M11 and H14; T5 opens M12; T6 opens B12 and B13; T7 opens C16; T11 opens X6. The Lean parts tie to Mathlib and to Physlib (formerly PhysLean; github.com/leanprover-community/physlib, on Lean v4.36.0), whose folders `Physlib/Thermodynamics` (ideal gas, temperature) and `Physlib/StatisticalMechanics` (canonical and microcanonical ensembles) this shelf uses.

## Summary

| Code | Title | Level | Year | Pages | Milestone |
| --- | --- | --- | --- | --- | --- |
| T1 | Thermal Physics | undergraduate | 2 | 380 | The second law and the Carnot limit, with entropy measured in the kitchen |
| T2 | Statistical Mechanics | undergraduate | 3 | 450 | Thermodynamics from the partition function, and Bose-Einstein condensation |
| T3 | Kinetic Theory and Transport | graduate | | 400 | The Boltzmann equation and transport coefficients by Chapman-Enskog |
| T4 | Phase Transitions and the Renormalization Group | graduate | | 480 | Critical exponents from Wilson's renormalization group |
| T5 | Nonequilibrium Statistical Physics | graduate | | 450 | The fluctuation-dissipation theorem and the Jarzynski equality, tested on data |
| T6 | Complex Systems and Networks | graduate | | 400 | The epidemic threshold of a scale-free network, checked on real networks |
| T7 | Disordered Systems and Spin Glasses | research | | 420 | The Parisi solution of the Sherrington-Kirkpatrick model |
| T8 | Exactly Solvable Models | research | | 420 | Onsager's solution, the Bethe ansatz and the exact KPZ distributions |
| T9 | Stochastic Thermodynamics and the Physics of Information | research | | 380 | Landauer's bound, derived and compared with its experimental tests |
| T10 | Active Matter | research | | 380 | Flocking and motility-induced phase separation from hydrodynamic theory |
| T11 | Statistical Physics of Learning | research | | 380 | Gardner's capacity of the perceptron and the Hopfield model's memory |

Totals: 11 volumes, 4,540 pages. Undergraduate: 2 volumes, 830 pages (year 2: 1 volume, 380 pages; year 3: 1 volume, 450 pages). Graduate: 4 volumes, 1,730 pages. Research: 5 volumes, 1,980 pages.

## Undergraduate

### T1 Thermal Physics

```yaml
code: T1
title: Thermal Physics
slug: thermal-physics
shelf: T
level: undergraduate
year: 2
prereqs: [M1]
math3: [math3:N2, math3:P1]
pages: 380
physh: ["Statistical Physics & Thermodynamics"]
status: planned
```

**Why read it.** Engines, fridges, weather and stars all obey a few laws about heat. In this volume you measure temperature, heat and work with cheap sensors, and you learn the laws of thermodynamics that limit every machine. At the end you can say why no engine beats the Carnot efficiency, and you can measure the entropy that a melting ice cube gains.

**Milestone.** The second law of thermodynamics in the forms of Kelvin, Clausius and Carathéodory, the Carnot efficiency 1 - T_c/T_h that follows from it, and entropy as a state function, checked by a home measurement of the entropy of fusion of ice and by the efficiency of a toy Stirling engine against its Carnot limit.

**Chapters.** Part I Temperature and energy. 1 Temperature: what does a thermometer measure? The zeroth law, thermometers and the ideal-gas scale. 2 The ideal gas: why does a tyre go soft in winter? The equation of state, and the kinetic picture of pressure from M1. 3 Heat and work: where does the energy go when you stir a cup? The first law, work in quasi-static processes, Joule's experiment. 4 Heat capacity and latent heat: why does a lake freeze slowly? Specific heats, calorimetry, phase changes. 5 Heat transfer: why does a metal spoon feel cold? Conduction, convection, Newton's law of cooling, radiation and the Stefan-Boltzmann law. Part II The second law. 6 Engines: why can a car engine not use all its fuel energy? Cycles, efficiency, the Carnot cycle. 7 The second law: why does heat flow from hot to cold? Kelvin and Clausius statements and their equivalence. 8 Entropy: what quantity always grows? Clausius's inequality, entropy as a state function, the arrow of time. 9 Fridges and heat pumps: how can a heat pump give more heat than the electrical energy it uses? Coefficients of performance and real cycles. Part III Thermodynamic potentials. 10 Free energies: what can a battery do? Helmholtz and Gibbs energies, available work. 11 Maxwell relations: why does a rubber band warm when stretched? Partial derivatives and their identities (math3:N2). 12 Phase equilibria: why does water boil at a lower temperature on a mountain? The Clausius-Clapeyron equation and phase diagrams. 13 Real gases: why does a gas liquefy? The van der Waals equation, the critical point and the Joule-Thomson effect. 14 A first look at statistics: why does entropy count something? The Maxwell-Boltzmann speed distribution and Boltzmann's S = k ln W, the bridge to T2.

**Experiments.** Home labs with a kitchen scale, a kettle with a plug-in energy meter, an Arduino or ESP32, DS18B20 temperature probes and a BMP280 pressure sensor: Newton's law of cooling of a cup of water, fitted to an exponential; the specific heat of water from the kettle energy meter; the latent heat of fusion of ice by mixing ice and warm water on the scale, and from it the entropy of fusion; the specific heat of coins or steel nuts by the method of mixtures (Dulong-Petit); Boyle's and Charles's laws in a sealed syringe with the BMP280; absolute zero by extrapolating the pressure of a sealed jar in ice water and boiling water; a rubber band stretched and released against a DS18B20 or the lips, to show the entropy of a polymer; the boiling point of water against pressure in a sealed syringe (Clausius-Clapeyron); a toy Stirling engine on a cup of hot water, with its speed and the two temperatures logged; the Stefan-Boltzmann law with an infrared thermometer on a heated pan. Historic and real data: Joule's 1850 paddle-wheel results; Andrews's 1869 isotherms of carbon dioxide; steam tables and the properties of water and nitrogen from the NIST Chemistry WebBook (fluid properties), used for real cycles and the van der Waals fit.

**Simulations.** `cooling`: fits Newton's law of cooling to logged data; check: the fitted time constant on synthetic data with known noise. `cycle`: computes work, heat and efficiency of Otto, Diesel, Stirling and Carnot cycles for an ideal gas; check: the Carnot efficiency 1 - T_c/T_h and the closure of the first law around each cycle. `vdw`: van der Waals isotherms with the Maxwell construction; check: the critical constants p_c = a/27b², V_c = 3b, T_c = 8a/27Rb. `gasbox`: hard discs in a box by event-driven molecular dynamics; check: the pressure against the ideal-gas law at low density and the Maxwell-Boltzmann speed distribution. `clapeyron`: integrates the Clausius-Clapeyron equation; check: the vapour pressure of water against the NIST data within the fit range.

**Sources.** Schroeder, *An Introduction to Thermal Physics* (2000); Blundell and Blundell, *Concepts in Thermal Physics* (2nd edition, 2010); Callen, *Thermodynamics and an Introduction to Thermostatistics* (2nd edition, 1985); Fermi, *Thermodynamics* (1937).

**Lean.** Physlib has an ideal gas and a temperature type (`Physlib/Thermodynamics/IdealGas`, `Physlib/Thermodynamics/Temperature`), so the equation of state and the work of isothermal and adiabatic processes can be stated and checked. Mathlib has the partial derivatives and the convexity results that the Maxwell relations and the stability conditions use, so Lean boxes check the Maxwell relations as identities of second derivatives, the Carnot efficiency from the cycle, and the critical constants of the van der Waals gas. The equivalence of the Kelvin and Clausius statements is a logical argument about machines, with no Lean support today; it gets a written proof. Units of every displayed equation are checked with ../43-lean.md.

**Links.** Math 3.0: math3:N2 (partial derivatives and exact differentials), math3:P1 (probability for the speed distribution). Opens: T2, A2 Stars and B2 Energy and Environmental Physics.

### T2 Statistical Mechanics

```yaml
code: T2
title: Statistical Mechanics
slug: statistical-mechanics
shelf: T
level: undergraduate
year: 3
prereqs: [T1, Q2]
math3: []
pages: 450
physh: ["Statistical Physics & Thermodynamics"]
status: planned
```

**Why read it.** In T1 entropy and temperature were measured; here they are computed from the motion of atoms. You learn one rule, the Boltzmann factor, and with it you derive the heat capacity of a solid, the colour of a hot body, the pressure of a white dwarf and the condensation of a gas of atoms at a billionth of a kelvin.

**Milestone.** The partition function as the source of all equilibrium thermodynamics, used to derive the Debye heat capacity of solids, the ideal Fermi and Bose gases, and the Bose-Einstein condensation temperature, compared with the 1995 condensates in rubidium and sodium and with measured heat capacities.

**Chapters.** Part I Foundations. 1 Counting states: why does entropy count something? Microstates, macrostates, the microcanonical ensemble and the Boltzmann entropy. 2 Temperature from counting: what is temperature? Two systems in thermal contact, the Einstein solid, and the second law as overwhelming probability. 3 The canonical ensemble: why does the Boltzmann factor appear everywhere? The partition function, free energy and fluctuations. 4 Entropy and information: what does entropy measure? Gibbs and Shannon entropy, maximum entropy as an inference rule. 5 The grand canonical ensemble: how do you treat open systems? Chemical potential and particle exchange. Part II Classical and quantum gases. 6 Classical ideal gases: why is the heat capacity of air 5/2 k per molecule? Equipartition and its failure, rotational and vibrational modes. 7 Brownian motion: how did Einstein and Perrin prove that atoms exist? Diffusion and the Einstein relation. 8 Quantum statistics: why do identical particles change the counting? Fermi-Dirac and Bose-Einstein distributions. 9 Photons and phonons: why does the heat capacity of a solid fall at low temperature? Planck's law recalled from Q1, the Einstein and Debye models. 10 Fermi gases: why does a metal's electron gas barely store heat? Degenerate electrons, white dwarfs and the Chandrasekhar limit. 11 Bose gases: how does a gas condense into one quantum state? Bose-Einstein condensation, superfluid helium as a first view. Part III Interactions. 12 Interacting systems: why do real gases deviate? The virial expansion and the second virial coefficient. 13 The Ising model: how does a magnet order? Mean-field theory, spontaneous magnetization and the critical point. 14 Monte Carlo methods: how do you compute what you cannot solve? Importance sampling, the Metropolis algorithm, and the Ising model on a computer.

**Experiments.** Home labs: Brownian motion of milk fat droplets or polystyrene beads under a phone microscope (a clip-on lens), tracked in Tracker, with the diffusion constant giving Boltzmann's constant and so Avogadro's number as Perrin did; the barometric formula from a BMP280 on the stairs of a tall building, as a test of the Boltzmann factor; Johnson noise from E2 as a measurement of k_B T; the spectrum of a lamp filament through the phone spectrometer of E3, fitted to Planck's law; Dulong-Petit heat capacities of metals from T1, compared with the Debye curve at room temperature; coins and dice to show how entropy peaks in large systems. Real data: Perrin's 1909 tables of Brownian displacements; the COBE FIRAS spectrum of the cosmic microwave background (NASA LAMBDA), fitted to a blackbody; heat capacities of copper, silver and diamond from published tables, fitted to the Debye model; the condensation data of Anderson et al. (Science, 1995) and Davis et al. (Physical Review Letters, 1995); second virial coefficients of argon and nitrogen from published compilations.

**Simulations.** `einsteinsolid`: counts microstates of two Einstein solids; check: the most probable division of energy and the entropy against Stirling's approximation. `ensembles`: computes partition functions of two-level systems and oscillators; check: the Schottky anomaly peak and the high-temperature equipartition limit. `brownian`: random walks and the analysis of tracked trajectories; check: the mean square displacement 2Dt on synthetic data. `debye`: the Debye heat capacity by numerical integration; check: the T³ law at low T and Dulong-Petit at high T. `bec`: the ideal Bose gas in a harmonic trap; check: the condensate fraction 1 - (T/T_c)³. `ising2d`: Metropolis Monte Carlo of the 2D Ising model; check: the energy and magnetization against Onsager's exact result away from the critical point (exact solution in T8).

**Sources.** Reif, *Fundamentals of Statistical and Thermal Physics* (1965); Kardar, *Statistical Physics of Particles* (2007); Pathria and Beale, *Statistical Mechanics* (3rd edition, 2011); Schroeder, *An Introduction to Thermal Physics* (2000) for the bridge from T1.

**Lean.** Physlib has the canonical and microcanonical ensembles (`Physlib/StatisticalMechanics/CanonicalEnsemble`, `Physlib/StatisticalMechanics/MicroCanonicalEnsemble`) and a Boltzmann constant, so the partition function, mean energy and the relation F = -k_B T ln Z can be stated and checked for finite systems. Mathlib has Stirling's formula, the Gaussian integral, the function x log x with its convexity, and finite probability, so Lean boxes check the Gibbs inequality (maximum entropy at the uniform distribution), equipartition for a quadratic energy, and the two-level and oscillator partition functions. The thermodynamic limit, the Bose-Einstein condensation in infinite volume and the Ising phase transition have little support today. Units of every displayed equation are checked.

**Links.** Math 3.0: math3:P1 (probability), math3:P5 (entropy), math3:N8 (Fourier series for phonons), math3:C13 (Monte Carlo methods), math3:C19 (statistical mechanics, the mathematical treatment). Opens: T3, T4, T5, Q7, Q8, C1, C4, A8, B3 and B7.

## Graduate

### T3 Kinetic Theory and Transport

```yaml
code: T3
title: Kinetic Theory and Transport
slug: kinetic-theory-and-transport
shelf: T
level: graduate
prereqs: [T2, M5]
math3: []
pages: 400
physh: ["Statistical Physics & Thermodynamics", "Fluid Dynamics"]
status: planned
state: 2026-12
```

**Why read it.** Why does honey flow slowly and why does copper conduct heat well? This volume answers with kinetic theory: the Boltzmann equation follows the distribution of particle velocities, and from it you derive viscosity, heat conduction and the equations of fluid mechanics. You also meet the old puzzle of how reversible collisions give an irreversible equation, and the 2025 work that addresses Hilbert's sixth problem.

**Milestone.** The Boltzmann equation, the H-theorem and the Chapman-Enskog expansion, which gives the Navier-Stokes equations with the viscosity and thermal conductivity of a dilute gas, compared with measured transport coefficients of the noble gases.

**Chapters.** 1 Mean free path: why does a smell cross a room slowly? Collision rates, cross-sections, elementary transport estimates. 2 The Liouville equation and the BBGKY hierarchy: how do you go from N particles to one distribution? Reduced distributions and the closure problem. 3 The Boltzmann equation: what does molecular chaos assume? The collision integral and its conservation laws. 4 The H-theorem: why does entropy grow? Loschmidt's and Zermelo's objections, and Lanford's theorem for short times. 5 Hydrodynamics from kinetics: where do the Navier-Stokes equations come from? The Chapman-Enskog and Hilbert expansions. 6 Transport coefficients: how does viscosity depend on temperature? Results for hard spheres and real potentials, the Eucken ratio. 7 Relaxation-time models: how do you solve the Boltzmann equation in practice? The BGK model, the lattice Boltzmann method. 8 Rarefied gases: what happens when the mean free path is long? Knudsen number, slip, the DSMC method. 9 Electrons in solids: why does a metal conduct? The Boltzmann equation for electrons, the Drude and Sommerfeld models, the Wiedemann-Franz law. 10 Phonons and heat: why is diamond a good conductor of heat? Phonon transport, Umklapp scattering. 11 Dense fluids and plasmas: what changes when collisions are not binary? The Enskog theory, Fokker-Planck and Landau collision operators (plasma kinetics in E8). 12 Hydrodynamics beyond gases: when do electrons flow like a fluid? Viscous electron flow, relativistic fluids and the viscosity bound.

**Experiments.** Real data: viscosity and thermal conductivity of helium, argon, nitrogen and water against temperature from the NIST Chemistry WebBook fluid data, fitted to Chapman-Enskog for hard spheres and for the Lennard-Jones potential; Maxwell's 1866 measurements of gas viscosity independent of pressure; electrical and thermal conductivities of metals from published tables, to test the Wiedemann-Franz law; thermal conductivity of silicon and diamond against temperature from published data; viscous electron flow in graphene (Bandurin et al., Science, 2016; Crossno et al., Science, 2016, on the breakdown of Wiedemann-Franz in a Dirac fluid), re-analysed from their published figures. A home check: the viscosity of air from the terminal speed of a light sphere (M5) and its independence of pressure.

**Simulations.** `mfp`: hard-sphere molecular dynamics; check: the measured mean free path against 1/(√2 n σ). `dsmc`: direct simulation Monte Carlo of a shear flow; check: the viscosity against the Chapman-Enskog hard-sphere value at small Knudsen number. `bgk`: a lattice Boltzmann solver; check: Poiseuille flow in a channel against the parabolic profile. `htheorem`: a Kac ring and a discrete-velocity gas; check: H decreases monotonically in the gas and returns in the Kac ring after its period. `drude`: electrons with random scattering in a field; check: the conductivity ne²τ/m and the Wiedemann-Franz ratio for elastic scattering.

**Recent research.** Hydrodynamic electron flow in graphene and other clean conductors (Bandurin et al., 2016; Crossno et al., 2016) and its imaging (Sulpizio et al., Nature, 2019; Ku et al., Nature, 2020). The quark-gluon plasma as a near-perfect fluid with viscosity near the Kovtun-Son-Starinets bound (detail in H13). Rigorous derivation of kinetic and fluid equations: Deng, Hani and Ma posted in March 2025 (arXiv 2503.01800) a derivation of the Boltzmann equation for hard spheres over long times and, from it, of the equations of fluid mechanics, as an answer to part of Hilbert's sixth problem; a critical comment exists (arXiv 2504.06297), and the volume presents the result as a preprint under review. Open problems: kinetic theory of dense liquids, transport in strongly correlated systems (bad metals), and the derivation of turbulence closures.

**Sources.** Lifshitz and Pitaevskii, *Physical Kinetics* (Landau and Lifshitz volume 10, 1981); Chapman and Cowling, *The Mathematical Theory of Non-Uniform Gases* (3rd edition, 1970); Kardar, *Statistical Physics of Particles* (2007), chapter on kinetic theory; Cercignani, *The Boltzmann Equation and Its Applications* (1988).

**Lean.** Lean boxes check the collision invariants of the Boltzmann operator for a finite velocity model, the H-theorem for discrete-velocity gases (a statement about finite sums, using Mathlib's convexity of x log x), and the Wiedemann-Franz ratio in the Sommerfeld model. Lanford's theorem and the 2025 derivation are far beyond Mathlib, which has no theory of the Boltzmann equation; see math3:N31 for the mathematics. Units of every displayed equation are checked.

**Links.** Math 3.0: math3:N31 (kinetic theory), math3:C19 (statistical mechanics), math3:C10 (numerical PDE for lattice Boltzmann). Opens: E8 Plasma Physics and H13 Heavy-Ion Collisions and the Quark-Gluon Plasma; connects to M5 and M11.

### T4 Phase Transitions and the Renormalization Group

```yaml
code: T4
title: Phase Transitions and the Renormalization Group
slug: phase-transitions-and-the-renormalization-group
shelf: T
level: graduate
prereqs: [T2]
math3: [math3:C19]
pages: 480
physh: ["Statistical Physics & Thermodynamics", "Condensed Matter, Materials & Applied Physics"]
status: planned
state: 2026-12
```

**Why read it.** Water at its critical point, a magnet at its Curie point and a superfluid at its lambda point share the same exponents, though their atoms differ. This volume explains why: the renormalization group shows that near a critical point only symmetry and dimension matter. You learn to compute critical exponents and to compare them with the most precise measurements in physics.

**Milestone.** Wilson's renormalization group and the epsilon expansion, which give the critical exponents of the Ising and O(n) classes, compared with Monte Carlo results, with the conformal bootstrap and with experiments, including the specific-heat exponent of helium measured in orbit.

**Chapters.** Part I Phenomena. 1 Phases and transitions: what changes at a phase transition? Order parameters, first- and second-order transitions, the data of critical opalescence. 2 Landau theory: why does mean-field theory work so often? The free energy expansion, symmetry breaking and the mean-field exponents. 3 Fluctuations: when does mean-field theory fail? Correlation functions, the Ginzburg criterion, upper critical dimension. 4 Scaling: why do exponents obey relations? The scaling hypothesis, Widom and Kadanoff, hyperscaling. Part II The renormalization group. 5 Real-space RG: how do you coarse-grain a lattice? Block spins, decimation in one and two dimensions. 6 Wilson's RG: what is a fixed point? Flows, relevant and irrelevant operators, universality. 7 The epsilon expansion: how do you compute exponents below four dimensions? The Gaussian and Wilson-Fisher fixed points. 8 The O(n) models: why are magnets and superfluids alike? Continuous symmetry, Goldstone modes, the Mermin-Wagner theorem. 9 Topological transitions: how can a two-dimensional system order without long-range order? Vortices and the Kosterlitz-Thouless transition (2016 Nobel Prize). Part III Beyond the basics. 10 Percolation: when does a random network connect? Percolation as a geometric phase transition, its exponents and RG. 11 Finite-size scaling and Monte Carlo: how do you get exponents from simulations? Cluster algorithms, Binder cumulants. 12 Conformal invariance: what more symmetry does a critical point have? Conformal field theory in two dimensions (full treatment in H14) and the conformal bootstrap. 13 Quantum phase transitions: what happens at zero temperature? The transverse-field Ising model and quantum criticality (more in C11 and C13). 14 Dynamics near criticality: why does everything slow down? Critical slowing down and dynamic universality classes.

**Experiments.** Real data: liquid-vapour coexistence curves of carbon dioxide and other fluids near their critical points from the NIST Chemistry WebBook, fitted for the exponent β; Guggenheim's 1945 corresponding-states data; the specific heat of helium near the lambda point measured on the Space Shuttle (Lipa et al., Physical Review B, 2003), giving α ≈ -0.0127; neutron-scattering data on magnetic critical exponents from published papers; the Kosterlitz-Thouless jump in the superfluid density of helium films (Bishop and Reppy, Physical Review Letters, 1978) and in a two-dimensional atomic gas (Hadzibabic et al., Nature, 2006); percolation in a home experiment with a sheet of conductive paper and a hole punch, measuring conductance against the fraction removed.

**Simulations.** `landau`: minimizes Landau free energies; check: the mean-field exponents β = 1/2, γ = 1 and δ = 3. `decimation`: real-space RG of the 1D Ising chain and the 2D Migdal-Kadanoff scheme; check: the exact 1D recursion and the approximate 2D critical coupling. `wolff`: cluster Monte Carlo of the 3D Ising model with finite-size scaling; check: the critical temperature and exponent ν against published high-precision values. `percolation`: site percolation with Hoshen-Kopelman; check: the 2D square-lattice threshold near 0.5927 and the fractal dimension 91/48. `xy2d`: Monte Carlo of the 2D XY model; check: the helicity modulus jump of 2/π at the KT transition. `epsilon`: evaluates the epsilon expansion to second order; check: the published coefficients of ν and η.

**Recent research.** The conformal bootstrap now gives the 3D Ising exponents to more digits than Monte Carlo (Kos, Poland, Simmons-Duffin and Vichi, Journal of High Energy Physics, 2016). For the O(2) class, the bootstrap (Chester et al., Journal of High Energy Physics, 2020) agrees with Monte Carlo, and both disagree with the space-shuttle value of α for helium (Lipa et al., 2003) by about 8 standard deviations, an open puzzle. In mathematics, Smirnov proved the conformal invariance of critical percolation and of the 2D Ising model (Fields Medal 2010), and Duminil-Copin's work on lattice models received the Fields Medal in 2022. The 2016 Nobel Prize in Physics went to Thouless, Haldane and Kosterlitz for topological phase transitions. Open problems: the O(2) helium discrepancy, a proof of conformal invariance in three dimensions, and deconfined quantum criticality.

**Sources.** Goldenfeld, *Lectures on Phase Transitions and the Renormalization Group* (1992); Kardar, *Statistical Physics of Fields* (2007); Cardy, *Scaling and Renormalization in Statistical Physics* (1996); Chaikin and Lubensky, *Principles of Condensed Matter Physics* (1995).

**Lean.** Lean boxes check the minimization of the Landau free energy and the mean-field exponents, the exact RG recursion of the 1D Ising chain, and the scaling relations as algebra. Mathlib has no lattice models or phase transitions; the Peierls argument for the 2D Ising model is a formalization target of this volume (Mathlib has the combinatorics and the probability that it needs). Physlib's canonical ensemble gives the finite-volume Gibbs measure. The RG beyond these examples has little support: it rests on approximations without error bounds.

**Links.** Math 3.0: math3:C19 (statistical mechanics), math3:P10 (percolation and lattice models), math3:P12 (Schramm-Loewner evolution), math3:C13 (Monte Carlo methods). Opens: M11 Turbulence, T7, T8 and H14 Conformal Field Theory.

### T5 Nonequilibrium Statistical Physics

```yaml
code: T5
title: Nonequilibrium Statistical Physics
slug: nonequilibrium-statistical-physics
shelf: T
level: graduate
prereqs: [T2]
math3: [math3:P4]
pages: 450
physh: ["Statistical Physics & Thermodynamics", "Nonlinear Dynamics"]
status: planned
state: 2026-12
```

**Why read it.** Most of the world is not in equilibrium: a cell, a current-carrying wire, a growing crystal. This volume gives the tools for systems driven away from equilibrium: random walks and the Langevin equation, linear response, and the exact fluctuation theorems found since 1993, which hold far from equilibrium and have been tested with single molecules.

**Milestone.** The fluctuation-dissipation theorem and the Green-Kubo relations, derived from linear response and checked on the Johnson noise of E2 and on Brownian particles, and the Jarzynski equality and Crooks theorem, tested on published single-molecule pulling data.

**Chapters.** Part I Stochastic processes. 1 Random walks: why do diffusing particles spread as √t? Random walks, the central limit theorem, first passage. 2 The Langevin equation: how does a particle feel the bath? Friction, noise and the Einstein relation. 3 Fokker-Planck equations: how does a probability density move? Drift and diffusion, stationary states, Kramers escape. 4 Master equations: how do jumps between states evolve? Markov chains, detailed balance, spectral gaps (math3:P4). Part II Linear response. 5 Response and fluctuation: why does a noisy resistor also dissipate? The fluctuation-dissipation theorem, Johnson-Nyquist noise. 6 Green-Kubo relations: how do you compute viscosity from equilibrium fluctuations? Time correlations and transport coefficients. 7 Onsager reciprocity: why are thermoelectric coefficients linked? Microscopic reversibility and the Onsager relations. Part III Far from equilibrium. 8 Fluctuation theorems: can a small system run backward? Evans-Searles, Gallavotti-Cohen, Jarzynski and Crooks (stochastic thermodynamics in T9). 9 Large deviations: how rare is a rare event? Rate functions and the Gärtner-Ellis theorem. 10 Driven lattice gases: what does a traffic jam have in common with a molecular motor? The asymmetric exclusion process. 11 Absorbing-state transitions: how does an epidemic die out? Directed percolation and contact processes. 12 Growth and roughening: why does a burning paper front have universal roughness? The Edwards-Wilkinson and KPZ equations (exact results in T8). 13 Glassy dynamics and aging: why does a glass never reach equilibrium? Trap models and the failure of FDT.

**Experiments.** Real data: Perrin's tables (T2); Kappler's 1931 torsion-mirror measurement of Avogadro's number from Brownian rotation; the instantaneous velocity of a Brownian particle in air (Li, Kheifets, Medellin and Raizen, Science, 2010); Johnson noise from E2 against the fluctuation-dissipation theorem; RNA hairpin pulling experiments that tested Jarzynski's equality (Liphardt et al., Science, 2002) and Crooks's theorem (Collin et al., Nature, 2005), re-analysed from their published work distributions; directed percolation in turbulent liquid crystals (Takeuchi, Kuroda, Chaté and Sano, Physical Review Letters, 2007); KPZ growth in the same system (Takeuchi and Sano, Physical Review Letters, 2010). A home check: the rise of a burning paper front filmed with a phone, with its roughness exponent estimated.

**Simulations.** `langevin`: integrates overdamped and underdamped Langevin equations; check: the Einstein relation and the equilibrium Boltzmann distribution in a harmonic trap. `kramers`: escape over a barrier; check: the Kramers rate in the high-friction limit. `fdt`: computes response and correlation of a Brownian particle; check: the FDT ratio equals k_B T in equilibrium and departs from it in a driven case. `jarzynski`: pulls a particle through a potential; check: the exponential average of work equals ΔF to statistical error, and the Crooks crossing point. `tasep`: the totally asymmetric exclusion process; check: the current-density relation and the phase diagram with open boundaries. `kpz`: a ballistic deposition and a discretized KPZ equation; check: the exponents β = 1/3 and α = 1/2 in one dimension.

**Recent research.** Fluctuation theorems have become standard tools for single-molecule and colloidal experiments, with Jarzynski and Crooks tested from 2002 on. The KPZ class was seen in growing interfaces of liquid crystals in 2010 (Takeuchi and Sano), and the exact one-dimensional distributions are now known (T8). Macroscopic fluctuation theory (Bertini, De Sole, Gabrielli, Jona-Lasinio and Landim, Reviews of Modern Physics, 2015) gives a general theory of fluctuations in driven diffusive systems. Thermodynamic uncertainty relations (Barato and Seifert, 2015) are treated in T9. Open problems: a general theory of nonequilibrium steady states, the glass transition, and the relation between large deviations and the response of driven systems.

**Sources.** van Kampen, *Stochastic Processes in Physics and Chemistry* (3rd edition, 2007); Zwanzig, *Nonequilibrium Statistical Mechanics* (2001); Livi and Politi, *Nonequilibrium Statistical Physics: A Modern Perspective* (2017); Touchette, "The large deviation approach to statistical mechanics" (Physics Reports, 2009).

**Lean.** Mathlib has Markov kernels, finite Markov chains in part, and probability theory with martingales and the strong law, so Lean boxes check detailed balance and the stationary distribution of a finite chain, the Jarzynski equality for a finite-state Markov process (a statement about finite sums), and the Gaussian solution of the Ornstein-Uhlenbeck process. Mathlib has no Brownian motion or stochastic calculus yet, so the Langevin equation and the Fokker-Planck derivation get written proofs with a link to math3:P6. Units of every displayed equation are checked.

**Links.** Math 3.0: math3:P4 (stochastic processes), math3:P6 (stochastic calculus), math3:P13 (interacting particles and KPZ universality), math3:P11 (stochastic PDE). Opens: M12 Pattern Formation and Self-Organization, T6, T9 and T10.

### T6 Complex Systems and Networks

```yaml
code: T6
title: Complex Systems and Networks
slug: complex-systems-and-networks
shelf: T
level: graduate
prereqs: [T5]
math3: [math3:D3]
pages: 400
physh: ["Networks", "Interdisciplinary Physics", "Statistical Physics & Thermodynamics"]
status: planned
state: 2026-12
```

**Why read it.** Epidemics, power grids, the brain and the web are large systems of parts joined by links. This volume shows how the tools of statistical physics, such as percolation, mean-field theory and synchronization, explain how such networks form, how they fail and how things spread on them. You test each model on real network data.

**Milestone.** The epidemic threshold of the SIS and SIR models on networks, which vanishes for scale-free degree distributions with a diverging second moment, derived with the heterogeneous mean-field theory and checked by simulation on real networks from open data sets.

**Chapters.** 1 Networks as data: what is a network and how do you measure it? Degree, paths, clustering, components; the reader's first network from open data. 2 Random graphs: what does a network look like by chance? Erdős-Rényi graphs and the emergence of the giant component. 3 Small worlds: why are you six steps from anyone? The Watts-Strogatz model. 4 Scale-free networks: why do some nodes have huge degree? Preferential attachment, the Barabási-Albert model, and the debate on how common power laws are. 5 Generating functions and percolation on networks: when does a network fall apart? The Molloy-Reed criterion and robustness to failure and attack. 6 Spreading: how fast does a disease cross a network? SIS and SIR models, the epidemic threshold, vaccination strategies. 7 Synchronization: how do fireflies flash together? The Kuramoto model, on lattices and networks. 8 Communities and inference: how do you find groups in a network? Modularity, stochastic block models and their phase transition of detectability. 9 Dynamics on networks: how does an opinion spread? Voter models, cascades and threshold models. 10 Self-organized criticality: why do avalanches have no typical size? The sandpile model, earthquakes and neuronal avalanches. 11 Multilayer and higher-order networks: what if links join more than two nodes? Multiplex networks, hypergraphs and simplicial complexes. 12 Complex systems in society: what can physics say about cities and markets? Scaling laws of cities, a first look at econophysics (detail in B13).

**Experiments.** Real data: networks from the Stanford Large Network Dataset Collection (SNAP) and the Netzschleuder network catalogue, including social, collaboration, road and protein networks; the US power grid network of Watts and Strogatz (1998), available in these collections; COVID-19 case data from the Johns Hopkins CSSE repository on GitHub, used to fit SIR models and to show their limits; earthquake catalogues from the USGS ComCat service, for the Gutenberg-Richter law; a home test of synchronization with metronomes on a board on two cans, filmed and analysed for phase locking.

**Simulations.** `graphs`: generates Erdős-Rényi, Watts-Strogatz and Barabási-Albert graphs; check: the giant component threshold at mean degree 1 and the degree exponent 3. `percnet`: random and targeted removal of nodes; check: the Molloy-Reed threshold for a configuration model. `epidemic`: SIS and SIR on networks with the Gillespie algorithm; check: the threshold of the heterogeneous mean-field theory on configuration models. `kuramoto`: the Kuramoto model; check: the critical coupling K_c = 2/(π g(0)) for a Lorentzian frequency distribution. `sandpile`: the Bak-Tang-Wiesenfeld sandpile; check: the power law of avalanche sizes and the abelian property. `sbm`: community detection in a stochastic block model; check: the detectability threshold of Decelle, Krzakala, Moore and Zdeborová.

**Recent research.** The question of how common scale-free networks are was raised by Broido and Clauset (Nature Communications, 2019), with replies that the volume presents. Explosive percolation (Achlioptas, D'Souza and Spencer, Science, 2009) was shown to be continuous in the limit (Riordan and Warnke, Science, 2011). Multilayer networks (Kivelä et al., Journal of Complex Networks, 2014) and higher-order networks (Battiston et al., Physics Reports, 2020) extend the theory beyond pairwise links. The COVID-19 pandemic from 2020 tested network epidemic models against data on a large scale. Open problems: prediction of cascades in real infrastructure, inference of network structure from dynamics, and the theory of higher-order interactions.

**Sources.** Newman, *Networks* (2nd edition, 2018); Barabási, *Network Science* (2016); Pastor-Satorras, Castellano, Van Mieghem and Vespignani, "Epidemic processes in complex networks" (Reviews of Modern Physics, 2015); Strogatz, *Sync* (2003).

**Lean.** Mathlib has simple graphs (`Mathlib/Combinatorics/SimpleGraph`), connectivity, degree sums and adjacency matrices, so Lean boxes check the handshake lemma, the generating-function identities of the configuration model for finite degree lists, and the linear stability of the Kuramoto incoherent state. The giant component of random graphs and the epidemic threshold are probabilistic limit theorems that Mathlib does not have; they get written proofs with a link to math3:D18. Physlib has no network content.

**Links.** Math 3.0: math3:D3 (graph theory), math3:D18 (random graphs), math3:P4 (stochastic processes), math3:N10 (dynamical systems for synchronization). Opens: B12 Physics of the Brain and B13 Physics of Society and Economics.

## Research

### T7 Disordered Systems and Spin Glasses

```yaml
code: T7
title: Disordered Systems and Spin Glasses
slug: disordered-systems-and-spin-glasses
shelf: T
level: research
prereqs: [T4]
math3: [math3:P8]
pages: 420
physh: ["Statistical Physics & Thermodynamics", "Condensed Matter, Materials & Applied Physics"]
status: planned
state: 2026-12
```

**Why read it.** A spin glass is a magnet in which the couplings have random signs, so no arrangement of spins satisfies them all. The theory of this simple model, found by Parisi from 1979 and proved by Guerra and Talagrand in 2003 to 2006, earned the 2021 Nobel Prize, and its ideas now reach optimization, inference and neural networks. This volume takes you from the experiments to the replica method, the cavity method and the proofs.

**Milestone.** The Parisi formula for the free energy of the Sherrington-Kirkpatrick model, with replica symmetry breaking and ultrametricity, its physical derivation by the replica and cavity methods, and the outline of the proof by Guerra and Talagrand.

**Chapters.** 1 Disorder in physics: why do impurities change everything? Quenched and annealed averages, self-averaging, the Harris criterion. 2 Spin glass experiments: what is seen in CuMn and AuFe? The susceptibility cusp, aging, memory and rejuvenation. 3 Models: what is the simplest spin glass? Edwards-Anderson and Sherrington-Kirkpatrick models, frustration. 4 The random energy model: what does a solvable glass look like? Derrida's REM and its freezing transition. 5 The replica method: how do you average a logarithm? Replica symmetry and its failure at low temperature. 6 Replica symmetry breaking: what is Parisi's solution? The order parameter function, ultrametricity, many pure states. 7 The cavity method and TAP: how do you solve a single sample? The TAP equations, belief propagation and its relation to replicas. 8 The proofs: is Parisi's formula true? Guerra's interpolation bound, Talagrand's proof, Panchenko's ultrametricity. 9 Short-range spin glasses: does RSB survive in three dimensions? Droplets against RSB, numerical evidence from dedicated machines. 10 Random field and localization: how does disorder change transitions and waves? The random-field Ising model, Imry-Ma, Anderson localization as a disordered problem (electrons in C8). 11 Optimization and constraint satisfaction: why are some problems hard? Random K-SAT, the satisfiability threshold, clustering of solutions. 12 Structural glasses and jamming: is a window glass a spin glass? Mean-field theory of glasses, the Gardner transition (more in C16). 13 Open problems: the nature of the 3D spin-glass phase, and algorithms that reach near-ground states.

**Experiments.** Real data from published work: the susceptibility cusp of AuFe (Cannella and Mydosh, Physical Review B, 1972); aging, memory and rejuvenation in spin glasses (Jonason et al., Physical Review Letters, 1998); the simulations of the Janus special-purpose computer on 3D Edwards-Anderson spin glasses, whose papers publish their measured overlaps and correlation lengths; the random K-SAT threshold measured on instances generated by the reader. The reader also uses the published SK ground-state energies from extrapolated numerics as a target for the code.

**Simulations.** `rem`: the random energy model; check: the freezing temperature 1/(2√ln 2) in units where the energies have variance N/2, and the entropy vanishing there. `skmc`: parallel tempering Monte Carlo of the SK model; check: the energy at low temperature approaches the Parisi ground state near -0.7632 per spin. `parisi`: solves the Parisi variational problem numerically with a finite number of RSB steps; check: the free energy against the published 1RSB and full RSB values. `tap`: iterates the TAP equations with approximate message passing; check: convergence above the de Almeida-Thouless line. `ksat`: random 3-SAT with a WalkSAT solver; check: the satisfiable fraction falls near α ≈ 4.27.

**Recent research.** Giorgio Parisi shared the 2021 Nobel Prize in Physics "for the discovery of the interplay of disorder and fluctuations in physical systems from atomic to planetary scales". Michel Talagrand received the 2024 Abel Prize, whose citation includes his proof of the Parisi formula. Panchenko proved ultrametricity for the mixed p-spin models (Annals of Mathematics, 2013). Montanari gave a message-passing algorithm that finds near-optimal states of the SK model (2019), and the overlap gap property explains when such algorithms fail. In glasses, the exact mean-field theory in infinite dimensions found a Gardner transition (Charbonneau, Kurchan, Parisi, Urbani and Zamponi, Nature Communications, 2014). The Janus collaboration continued large simulations of 3D spin glasses. Open problems: whether replica symmetry breaking holds in three dimensions, the theory of aging, and the computational complexity of finding ground states.

**Sources.** Mézard, Parisi and Virasoro, *Spin Glass Theory and Beyond* (1987); Mézard and Montanari, *Information, Physics, and Computation* (2009); Nishimori, *Statistical Physics of Spin Glasses and Information Processing* (2001); Talagrand, *Mean Field Models for Spin Glasses* (two volumes, 2011).

**Lean.** Lean boxes check the annealed free energy of the REM (a computation with Gaussian sums), Guerra's interpolation identity for Gaussian processes in finite dimension (Gaussian integration by parts is in reach of Mathlib's Gaussian measures), and the replica-symmetric equations as fixed-point statements. The Parisi formula and its proof are a large formalization project with no support today. Physlib has no disordered-system content.

**Links.** Math 3.0: math3:P8 (high-dimensional probability), math3:P9 (random matrices), math3:C13 (Monte Carlo methods). Opens: T11 Statistical Physics of Learning and C16 Glasses, Jamming and Granular Matter.

### T8 Exactly Solvable Models

```yaml
code: T8
title: Exactly Solvable Models
slug: exactly-solvable-models
shelf: T
level: research
prereqs: [T4]
math3: [math3:P13]
pages: 420
physh: ["Statistical Physics & Thermodynamics", "Condensed Matter, Materials & Applied Physics"]
status: planned
state: 2026-12
```

**Why read it.** A few models of interacting particles can be solved exactly, with no approximation. Their solutions test every approximate method, and since 2010 they have been seen in experiments: an E8 symmetry in a magnet, the Tracy-Widom distribution in growing interfaces, and generalized hydrodynamics in cold atoms. This volume teaches the methods and their tests.

**Milestone.** Onsager's solution of the 2D Ising model by the transfer matrix, the Bethe ansatz for the Heisenberg chain and the Lieb-Liniger gas, and the exact Tracy-Widom distributions of the one-dimensional KPZ class, each compared with numerics and with experiment.

**Chapters.** 1 Why exact solutions matter: what can a solved model teach? Integrability, conserved quantities and universality. 2 Transfer matrices: how does a 1D model solve itself? The 1D Ising and Potts models, and the transfer matrix of the 2D Ising model. 3 Onsager's solution: what is the free energy of the 2D Ising model? Free fermions, Kaufman's method, Yang's magnetization. 4 Vertex models and the Yang-Baxter equation: why do some models commute? Ice, the six- and eight-vertex models, Baxter's solution. 5 The coordinate Bethe ansatz: how do you solve a quantum chain? The Heisenberg XXX chain and its spectrum. 6 The algebraic Bethe ansatz: what structure lies behind it? R-matrices and the quantum inverse scattering method. 7 Bethe ansatz for gases: how do bosons in one dimension behave? Lieb-Liniger and Yang-Gaudin models, thermodynamic Bethe ansatz. 8 Integrable field theories: why does a magnet show E8? Zamolodchikov's E8 theory of the Ising model in a field. 9 Exclusion processes and KPZ: can a growth model be solved? The TASEP, Johansson's result and the Tracy-Widom distributions. 10 The KPZ fixed point: what is the universal limit? Exact solutions of the KPZ equation and the fixed point. 11 Generalized hydrodynamics: how does an integrable system relax? Generalized Gibbs ensembles and GHD. 12 Integrability in experiments: where are solved models seen? Quantum Newton's cradle, spin chains in neutron scattering, KPZ in liquid crystals and magnets.

**Experiments.** Real data from published experiments: the E8 spectrum in the Ising chain magnet CoNb2O6 (Coldea et al., Science, 2010), where the ratio of the first two masses is near the golden ratio; Tracy-Widom height distributions in turbulent liquid-crystal growth (Takeuchi and Sano, 2010); the quantum Newton's cradle (Kinoshita, Wenger and Weiss, Nature, 2006); a test of generalized hydrodynamics on an atom chip (Schemmer et al., Physical Review Letters, 2019); KPZ scaling of spin transport in the Heisenberg chain seen by neutron scattering in KCuF3 (Scheie et al., Nature Physics, 2021) and with cold atoms (Wei et al., Science, 2022). Inputs are the published figures and supplementary data.

**Simulations.** `transfer`: transfer matrices of Ising strips; check: convergence of the free energy to Onsager's formula as the strip widens. `onsager`: evaluates Onsager's free energy and Yang's magnetization; check: the critical temperature 2/ln(1 + √2) and the exponent 1/8. `bethe`: solves the Bethe equations of small Heisenberg chains; check: agreement with exact diagonalization of the same chain. `liebliniger`: solves the Lieb-Liniger equations for the ground state; check: the Tonks-Girardeau limit at strong coupling. `tasep`: simulates TASEP from a step initial condition; check: the fluctuations converge to the GUE Tracy-Widom distribution. `ghd`: a flea-gas model of generalized hydrodynamics; check: ballistic transport profiles against the GHD solution for hard rods.

**Recent research.** Coldea et al. (2010) saw the E8 masses in CoNb2O6. The KPZ height distributions were measured by Takeuchi and Sano (2010), and the exact solution of the KPZ equation for the narrow wedge was found in 2010 by Amir, Corwin and Quastel and by Sasamoto and Spohn. Matetski, Quastel and Remenik constructed the KPZ fixed point (Acta Mathematica, 2021). Generalized hydrodynamics was found in 2016 (Castro-Alvaredo, Doyon and Yoshimura, Physical Review X; Bertini, Collura, De Nardis and Fagotti, Physical Review Letters) and tested with atoms in 2019. KPZ scaling of spin transport in the isotropic Heisenberg chain was found numerically (Ljubotina, Žnidarič and Prosen, Nature Communications, 2017) and seen in experiments (2021, 2022). Open problems: the origin of KPZ in the Heisenberg chain, integrability breaking and thermalization, and the exact solution of the 3D Ising model.

**Sources.** Baxter, *Exactly Solved Models in Statistical Mechanics* (1982); Korepin, Bogoliubov and Izergin, *Quantum Inverse Scattering Method and Correlation Functions* (1993); Mussardo, *Statistical Field Theory* (2010); Corwin, "The Kardar-Parisi-Zhang equation and universality class" (Random Matrices: Theory and Applications, 2012).

**Lean.** Lean boxes check the 1D Ising transfer matrix solution, the Yang-Baxter equation for the six-vertex R-matrix as a matrix identity, the Bethe equations for two magnons, and the eigenvalues of small transfer matrices. Mathlib has the linear algebra for these finite statements. Onsager's solution in the thermodynamic limit, the Tracy-Widom limit and GHD are far from formalization. Physlib has no integrable-model content beyond its condensed-matter folder's lattice models, which the first chapters can cite.

**Links.** Math 3.0: math3:P13 (interacting particles and KPZ universality), math3:P9 (random matrices), math3:A9 (Lie algebras for E8 and quantum groups), math3:C39 (quantum many-body systems). Opens no volume on the catalogue; connects to C13 Frustrated Magnets and Quantum Spin Liquids, C15 Quantum Dynamics out of Equilibrium, Q14 Quantum Simulation and H14.

### T9 Stochastic Thermodynamics and the Physics of Information

```yaml
code: T9
title: Stochastic Thermodynamics and the Physics of Information
slug: stochastic-thermodynamics-and-the-physics-of-information
shelf: T
level: research
prereqs: [T5, Q5]
math3: [math3:P5]
pages: 380
physh: ["Statistical Physics & Thermodynamics", "Quantum Information, Science & Technology"]
status: planned
state: 2026-12
```

**Why read it.** Erasing one bit of memory costs at least k_B T ln 2 of heat. Landauer said so in 1961, and since 2012 experiments with colloids, magnets, single atoms and quantum gases have measured it. This volume builds thermodynamics for single small systems, such as a molecule, a bead or a bit, where fluctuations are as large as the averages, and it settles Maxwell's demon.

**Milestone.** Landauer's bound for the erasure of information, derived within stochastic thermodynamics and from the second law with feedback (Sagawa and Ueda), and compared with the experiments from Bérut et al. (2012) to the many-body test in ultracold gases (Aimet et al., 2025).

**Chapters.** 1 Maxwell's demon: can information beat the second law? Maxwell, Szilard's engine, Brillouin, and the resolution by Landauer and Bennett. 2 Stochastic energetics: what is heat for one particle? Sekimoto's definitions of work and heat on a trajectory. 3 Entropy production on a trajectory: what grows along a single path? System and medium entropy, the integral fluctuation theorem. 4 Fluctuation theorems revisited: what do they say about small machines? Detailed fluctuation theorems for steady states (the equilibrium-to-equilibrium forms are homed in T5). 5 Landauer's principle: why does erasing cost energy? The bound k_B T ln 2 and the conditions for reaching it. 6 Testing Landauer: how do you erase a bit made of one bead? Colloidal, feedback-trap, nanomagnet and single-atom experiments. 7 Information and feedback: how much work can a demon extract? Sagawa-Ueda relations, mutual information and the cost of measurement. 8 Finite-time thermodynamics: how fast can you erase? Optimal protocols, thermodynamic length and finite-time bounds. 9 Thermodynamic uncertainty relations: what is the cost of precision? The TUR of Barato and Seifert and its uses. 10 Molecular machines: how do motors and pumps work? Stochastic models of kinesin and F1-ATPase, efficiency at maximum power. 11 Quantum thermodynamics: what changes for quantum bits? Work in quantum systems, quantum Landauer, many-body erasure. 12 Thermodynamics of computation: what does it cost to compute? Reversible computing, the energy of real computers against the bound.

**Experiments.** Real data from published experiments: information-to-energy conversion with a colloidal particle on a spiral staircase potential (Toyabe et al., Nature Physics, 2010); erasure of a colloidal bit in a double-well trap (Bérut et al., Nature 483, 187, 2012); erasure in a feedback trap (Jun, Gavrilov and Bechhoefer, Physical Review Letters 113, 190601, 2014); erasure of nanomagnetic bits (Hong et al., Science Advances 2, e1501492, 2016); a Szilard engine with a single electron (Koski et al., PNAS, 2014); quantum Landauer erasure with a trapped ion (Yan et al., Physical Review Letters 120, 210601, 2018); Landauer erasure in a molecular nanomagnet (Gaudenzi et al., Nature Physics, 2018); finite-time Landauer bound (Proesmans, Ehrich and Bechhoefer, Physical Review Letters 125, 100602, 2020); many-body Landauer erasure in ultracold Bose gases (Aimet et al., Nature Physics 21, 1326, 2025); RNA and bead pulling data (T5). The reader re-analyses the published heat distributions against the bound.

**Simulations.** `erasure`: a Brownian particle in a double well under an erasure protocol; check: the mean dissipated heat approaches k_B T ln 2 as the protocol slows, and the excess falls as 1/τ. `szilard`: a Szilard engine with measurement errors; check: the extracted work bound k_B T times the mutual information. `trajentropy`: entropy production along trajectories of a driven Markov chain; check: the integral fluctuation theorem ⟨e^(-Δs)⟩ = 1. `tur`: computes current fluctuations of a molecular motor model; check: the TUR bound Var(J)/⟨J⟩² ≥ 2k_B/σ holds and is tight near equilibrium. `optimal`: optimal protocols for dragging a harmonic trap; check: the published jump solution of Schmiedl and Seifert (2007).

**Recent research.** The experimental tests of Landauer's bound run from 2012 to 2025 as listed above, and now include a finite-time bound (2020) and a many-body quantum test (2025). Barato and Seifert proposed the thermodynamic uncertainty relation (Physical Review Letters, 2015), and it was proved for Markov jump processes in the long-time limit by Gingrich, Horowitz, Perunov and England (Physical Review Letters, 2016); Horowitz and Gingrich reviewed it (Nature Physics, 2020). An on-chip autonomous Maxwell demon was built with single electrons (Koski et al., Physical Review Letters, 2015). Parrondo, Horowitz and Sagawa reviewed the thermodynamics of information (Nature Physics, 2015). Open problems: the energy cost of real computation far above the bound, thermodynamics of quantum measurement, and speed limits on thermodynamic processes.

**Sources.** Seifert, "Stochastic thermodynamics, fluctuation theorems and molecular machines" (Reports on Progress in Physics, 2012); Sekimoto, *Stochastic Energetics* (2010); Parrondo, Horowitz and Sagawa, "Thermodynamics of information" (Nature Physics, 2015); Peliti and Pigolotti, *Stochastic Thermodynamics: An Introduction* (2021).

**Lean.** Lean boxes check Landauer's bound for a finite-state system with a Markov erasure protocol (a statement about relative entropy of finite distributions, where Mathlib has the needed convexity), the integral fluctuation theorem for finite Markov chains, and the Sagawa-Ueda bound with mutual information. The TUR for Markov jump processes needs large-deviation theory that Mathlib lacks. Physlib's `QuantumInfo` folder (states, channels, entropy) supports the quantum chapter's statements on von Neumann entropy. Units of every displayed equation are checked.

**Links.** Math 3.0: math3:P5 (information theory), math3:P4 (stochastic processes), math3:P6 (stochastic calculus). Opens no volume on the catalogue; connects to Q7 Open Quantum Systems, B8 Molecular and Cellular Biophysics and B14 The Physics of Computing.

### T10 Active Matter

```yaml
code: T10
title: Active Matter
slug: active-matter
shelf: T
level: research
prereqs: [T5, C4]
math3: []
pages: 380
physh: ["Polymers & Soft Matter", "Physics of Living Systems", "Statistical Physics & Thermodynamics"]
status: planned
state: 2026-12
```

**Why read it.** A flock of birds, a swarm of bacteria and a film of molecular motors are made of parts that use energy to move. They break the rules of equilibrium physics: they order in two dimensions, separate into phases without attraction and flow without a pump. This volume gives the theory of such active matter and tests it on the experiments that shaped the field.

**Milestone.** The Toner-Tu theory of flocking, which explains true long-range order in two dimensions, and motility-induced phase separation from the dependence of speed on density, both checked against simulations and published experiments.

**Chapters.** 1 What is active matter? Energy input at the level of each particle, broken detailed balance, examples from cells to robots. 2 Active particles: how does a self-propelled particle move? Active Brownian and run-and-tumble particles, persistence and effective diffusion. 3 Active particles in confinement: why do swimmers gather at walls? Accumulation at boundaries, ratchets and the failure of an equation of state for pressure. 4 Motility-induced phase separation: why do repulsive swimmers cluster? Speed that falls with density, the spinodal and the theory of Cates and Tailleur. 5 The Vicsek model: how does a flock form? Alignment, noise and the order-disorder transition. 6 Toner-Tu hydrodynamics: why can a 2D flock have long-range order? The hydrodynamic equations, giant number fluctuations. 7 Active nematics: why do microtubule films churn? Defects, active turbulence and the flow of active liquid crystals. 8 Active suspensions: how do bacteria stir a fluid? Pushers and pullers, the instability of active suspensions, bacterial turbulence. 9 Biological active matter: how do tissues flow? Cell monolayers, topological defects and cell extrusion. 10 Odd and non-reciprocal matter: what if action does not equal reaction? Odd elasticity, odd viscosity and non-reciprocal phase transitions. 11 Active matter as machines: can you program active materials? Robots, colloidal rollers and control. 12 Open problems: a thermodynamics of active matter, and the link to stochastic thermodynamics (T9).

**Experiments.** Real data from published experiments: starling flocks in three dimensions (Ballerini et al., PNAS, 2008); active nematic microtubule films (Sanchez et al., Nature, 2012); flocks of Quincke rollers (Bricard et al., Nature, 2013); living crystals of light-activated colloids (Palacci et al., Science, 2013); bacterial turbulence (Wensink et al., PNAS, 2012); topological defects in epithelia and cell extrusion (Saw et al., Nature, 2017); odd elasticity (Scheibner et al., Nature Physics, 2020); non-reciprocal phase transitions (Fruchart, Hanai, Littlewood and Vitelli, Nature, 2021). The reader analyses published movies and supplementary data where the papers give them, and a home experiment: vibrated rice grains or small bristle robots in a tray, filmed with a phone, show collective motion and clustering.

**Simulations.** `abp`: active Brownian particles; check: the mean square displacement crosses from ballistic to diffusive with D_eff = D_t + v²/(2D_r) in two dimensions. `mips`: repulsive active Brownian discs; check: phase separation above a critical Péclet number and the coexisting densities against published values. `vicsek`: the Vicsek model; check: the order parameter against noise and the giant number fluctuations with exponent above 1/2. `tonertu`: a numerical solution of the Toner-Tu equations; check: the linear sound modes against the analytic dispersion. `activenematic`: a lattice Boltzmann or finite-difference model of an active nematic; check: the onset of active turbulence and the defect density against the active length scale. `nonreciprocal`: two species with non-reciprocal alignment; check: the chiral phase of Fruchart et al. appears.

**Recent research.** The field grew from Vicsek et al. (Physical Review Letters, 1995) and Toner and Tu (Physical Review Letters, 1995), and was reviewed by Marchetti et al. (Reviews of Modern Physics, 2013) and Bechinger et al. (Reviews of Modern Physics, 2016). The theory of motility-induced phase separation was reviewed by Cates and Tailleur (Annual Review of Condensed Matter Physics, 2015). Active nematics (2012), Quincke rollers (2013) and living crystals (2013) became model systems. Odd elasticity (2020) and non-reciprocal phase transitions (2021) opened the study of systems without action-reaction symmetry. Topological defects in tissues were linked to cell extrusion (2017). Open problems: a general thermodynamics of active matter, the role of hydrodynamic interactions, and the design of active materials that do work.

**Sources.** Marchetti et al., "Hydrodynamics of soft active matter" (Reviews of Modern Physics, 2013); Bechinger et al., "Active particles in complex and crowded environments" (Reviews of Modern Physics, 2016); Cates and Tailleur, "Motility-induced phase separation" (Annual Review of Condensed Matter Physics, 2015); Ramaswamy, "The mechanics and statistics of active matter" (Annual Review of Condensed Matter Physics, 2010).

**Lean.** Lean boxes check the effective diffusion constant of an active Brownian particle from its velocity autocorrelation (an exponential integral), the linear stability analysis of the homogeneous MIPS state (a polynomial condition), and the dispersion relation of Toner-Tu sound modes. The existence of long-range order in 2D flocks, and the hydrodynamic theories themselves, rest on RG arguments without Lean support. Physlib has no active-matter content.

**Links.** Math 3.0: math3:P4 (stochastic processes), math3:N9 (partial differential equations), math3:C23 (mathematical biology). Opens no volume on the catalogue; connects to M12, B3 Biological Physics and B8 Molecular and Cellular Biophysics.

### T11 Statistical Physics of Learning

```yaml
code: T11
title: Statistical Physics of Learning
slug: statistical-physics-of-learning
shelf: T
level: research
prereqs: [T7, F12]
math3: [math3:C12]
pages: 380
physh: ["Interdisciplinary Physics", "Statistical Physics & Thermodynamics", "Networks"]
status: planned
state: 2026-12
```

**Why read it.** The 2024 Nobel Prize in Physics went to John Hopfield and Geoffrey Hinton for neural networks built on the physics of magnets and of the Boltzmann distribution. This volume teaches that physics: how a network stores memories as energy minima, how many patterns a perceptron can learn, and how the replica and cavity methods of T7 predict the performance of learning machines, including the diffusion models that make images.

**Milestone.** Gardner's computation of the storage capacity of the perceptron (α_c = 2 for random patterns), the capacity of the Hopfield model (about 0.138 patterns per neuron), and the teacher-student learning curves, each derived by the replica method and checked by simulation.

**Chapters.** 1 Neurons and spins: why does a network of neurons look like a magnet? Binary neurons, couplings, energy functions. 2 The Hopfield model: how does a network remember? Hebbian learning, attractors, the energy landscape. 3 Capacity of the Hopfield model: how many memories fit? The Amit-Gutfreund-Sompolinsky solution and spin-glass states. 4 Boltzmann machines: how does a network learn a distribution? The Boltzmann machine of Ackley, Hinton and Sejnowski, contrastive divergence and restricted Boltzmann machines. 5 The perceptron: how much can one neuron learn? Gardner's volume computation and α_c = 2. 6 Teacher and student: how many examples does a network need? Generalization curves, phase transitions in learning. 7 Message passing for inference: how do you estimate signals in high dimensions? Approximate message passing and its state evolution. 8 Dynamics of learning: how does gradient descent move? Online learning, the dynamical mean-field theory of training. 9 Wide networks: what happens when a network has infinite width? Neural network Gaussian processes and the neural tangent kernel. 10 Overparametrization: why do huge networks not overfit? Double descent and random-features models. 11 Modern associative memory: what do transformers have to do with Hopfield? Dense associative memories and the attention mechanism. 12 Diffusion models: how does noise become an image? Score-based generation as a nonequilibrium process, speciation and collapse. 13 Open problems: scaling laws, feature learning and the limits of the replica method.

**Experiments.** Real data: the MNIST and CIFAR-10 image data sets, used to train Hopfield networks, restricted Boltzmann machines, perceptrons and small diffusion models in Go; the measured storage of correlated patterns against the random-pattern theory; learning curves of trained networks against teacher-student predictions; the published learning-curve and double-descent data of Belkin, Hsu, Ma and Mandal (PNAS, 2019) re-plotted against the random-features theory. The Nobel Committee's scientific background of 2024 is used as a map of the history.

**Simulations.** `hopfield`: stores and retrieves patterns; check: retrieval fails near 0.14 patterns per neuron for large networks, against the AGS value 0.138. `perceptron`: trains perceptrons on random labels; check: the fraction of solvable instances falls at α = 2 (Cover's theorem). `rbm`: trains a restricted Boltzmann machine on MNIST with contrastive divergence; check: the log-likelihood estimated by annealed importance sampling rises, and samples look like digits. `teacherstudent`: online learning of a teacher perceptron; check: the generalization error against the analytic ODEs of Saad and Solla. `amp`: approximate message passing for a linear model; check: the mean square error against the state evolution prediction. `diffusion`: a diffusion model on a mixture of Gaussians; check: the speciation time where the generated samples commit to a class, against Biroli et al. (2024).

**Recent research.** John Hopfield and Geoffrey Hinton received the 2024 Nobel Prize in Physics "for foundational discoveries and inventions that enable machine learning with artificial neural networks". Dense associative memories (Krotov and Hopfield, NeurIPS, 2016) have capacity that grows faster than linearly in the number of neurons, and the attention of transformers was shown to be an update of a modern Hopfield network (Ramsauer et al., ICLR, 2021). Double descent was named by Belkin et al. (2019) and computed exactly for random features (Mei and Montanari, Communications on Pure and Applied Mathematics, 2022). The neural tangent kernel (Jacot, Gabriel and Hongler, NeurIPS, 2018) describes very wide networks. Biroli, Bonnaire, de Bortoli and Mézard used statistical physics to find dynamical regimes of diffusion models, speciation and collapse (Nature Communications 15, 9957, 2024). Zdeborová and Krzakala (Advances in Physics, 2016), Bahri et al. (Annual Review of Condensed Matter Physics, 2020) and Carleo et al. (Reviews of Modern Physics, 2019) review the field. Open problems: a theory of feature learning, the origin of neural scaling laws, and the conditions under which replica predictions are exact for deep networks.

**Sources.** Engel and Van den Broeck, *Statistical Mechanics of Learning* (2001); Amit, *Modeling Brain Function: The World of Attractor Neural Networks* (1989); Zdeborová and Krzakala, "Statistical physics of inference: thresholds and algorithms" (Advances in Physics, 2016); Bahri et al., "Statistical mechanics of deep learning" (Annual Review of Condensed Matter Physics, 2020).

**Lean.** Lean boxes check that the Hopfield energy does not increase under asynchronous updates (a finite statement that Mathlib's linear algebra handles), Cover's counting of linearly separable dichotomies for points in general position, and the stationary points of the RBM likelihood as gradients. The replica computations are not rigorous and have no Lean support; where a proof exists (Gardner's capacity for the spherical perceptron, proved by Shcherbina and Tirozzi and by Talagrand) the volume cites it. Physlib has no learning content.

**Links.** Math 3.0: math3:C12 (mathematics of machine learning), math3:C29 (theory of deep learning), math3:P8 (high-dimensional probability), math3:P9 (random matrices). Opens: X6 Machine Learning and Physics.

## Coverage

The `physh` fields of shelf T cover nine APS PhySH disciplines. The table gives the volumes at each level; coverage.md has the full table across all shelves.

| PhySH discipline | Undergraduate | Graduate | Research |
| --- | --- | --- | --- |
| Statistical Physics & Thermodynamics | T1, T2 | T3, T4, T5, T6 | T7, T8, T9, T10, T11 |
| Fluid Dynamics | | T3 | |
| Condensed Matter, Materials & Applied Physics | | T4 | T7, T8 |
| Nonlinear Dynamics | | T5 | |
| Networks | | T6 | T11 |
| Interdisciplinary Physics | | T6 | T11 |
| Quantum Information, Science & Technology | | | T9 |
| Polymers & Soft Matter | | | T10 |
| Physics of Living Systems | | | T10 |

Statistical Physics & Thermodynamics has its main home here, with volumes at every level from year 2 to research. Networks also has its main home here: T6 is its graduate volume, and T11 its research volume on this shelf, since learning machines are networks of coupled units; coverage.md also names B13 as a research home. The other disciplines have their main homes on other shelves. Shelf T adds to them through kinetic theory (Fluid Dynamics), critical phenomena and disorder (Condensed Matter), stochastic dynamics (Nonlinear Dynamics), the thermodynamics of information (Quantum Information) and active matter (Polymers & Soft Matter, Physics of Living Systems).

## Concept homes

Each concept below has its home on shelf T: the volume that defines and explains it in full. Other volumes recall it in a paragraph and link here. Concepts used here but homed elsewhere are linked, not re-homed: Planck's law of black-body radiation (Q1), Johnson noise as a measured quantity (E2), Monte Carlo methods as numerical methods (F5), quantum information and the von Neumann entropy (Q5), open quantum systems and master equations for quantum states (Q7), Bose-Einstein condensates in experiment (Q8), Anderson localization of electrons (C8), glasses and jamming as materials (C16), turbulence (M11), conformal field theory (H14), neural networks as tools for physics (F12, X6).

| Concept | Home |
| --- | --- |
| Zeroth law and temperature scales | T1 |
| First law, heat and work, Joule's experiment | T1 |
| Ideal-gas law and the kinetic picture of pressure | T1 |
| Heat capacity, latent heat, calorimetry | T1 |
| Heat conduction, Newton's law of cooling, Stefan-Boltzmann law | T1 |
| Carnot cycle, heat engines, refrigerators, heat pumps | T1 |
| Second law (Kelvin, Clausius, Carathéodory) and entropy | T1 |
| Thermodynamic potentials, Maxwell relations | T1 |
| Clausius-Clapeyron equation, phase diagrams | T1 |
| Van der Waals equation, Joule-Thomson effect | T1 |
| Maxwell-Boltzmann speed distribution | T1 |
| Microcanonical, canonical and grand canonical ensembles | T2 |
| Boltzmann factor, partition function | T2 |
| Gibbs and Shannon entropy, maximum entropy | T2 |
| Equipartition theorem | T2 |
| Einstein relation and Perrin's measurement of Avogadro's number | T2 |
| Fermi-Dirac and Bose-Einstein statistics | T2 |
| Einstein and Debye models of heat capacity | T2 |
| Degenerate Fermi gas, white-dwarf pressure | T2 (the Chandrasekhar limit in stars: A2) |
| Bose-Einstein condensation (ideal gas theory) | T2 |
| Virial expansion | T2 |
| Ising model and mean-field theory | T2 |
| Metropolis algorithm (as statistical mechanics) | T2 |
| Mean free path, BBGKY hierarchy | T3 |
| Boltzmann equation, H-theorem, Lanford's theorem | T3 |
| Chapman-Enskog expansion, transport coefficients | T3 |
| Lattice Boltzmann and DSMC methods | T3 |
| Drude-Sommerfeld transport, Wiedemann-Franz law | T3 |
| Order parameter, Landau theory, Ginzburg criterion | T4 |
| Critical exponents, scaling relations, universality | T4 |
| Renormalization group, epsilon expansion | T4 |
| Mermin-Wagner theorem | T4 |
| Kosterlitz-Thouless transition | T4 |
| Percolation as a phase transition | T4 |
| Finite-size scaling, cluster Monte Carlo | T4 |
| Conformal bootstrap (as a tool for critical exponents) | T4 (conformal field theory: H14) |
| Random walks, first passage | T5 |
| Langevin and Fokker-Planck equations, Kramers escape | T5 |
| Classical master equation, detailed balance | T5 |
| Linear response, fluctuation-dissipation theorem | T5 |
| Green-Kubo relations, Onsager reciprocity | T5 |
| Jarzynski equality, Crooks theorem, Evans-Searles and Gallavotti-Cohen theorems | T5 |
| Large deviations in physics | T5 |
| Asymmetric exclusion process | T5 |
| Directed percolation and absorbing-state transitions | T5 |
| Edwards-Wilkinson and KPZ equations (scaling) | T5 |
| Aging and glassy dynamics (stochastic models) | T5 |
| Random graphs, small-world and scale-free networks | T6 |
| Percolation on networks, network robustness | T6 |
| Epidemic models on networks, epidemic threshold | T6 |
| Kuramoto model and synchronization | T6 |
| Community detection, stochastic block model | T6 |
| Self-organized criticality, sandpile model | T6 |
| Multilayer and higher-order networks | T6 |
| Quenched disorder, Harris criterion | T7 |
| Edwards-Anderson and Sherrington-Kirkpatrick models | T7 |
| Random energy model | T7 |
| Replica method, replica symmetry breaking, Parisi formula | T7 |
| Cavity method, TAP equations, belief propagation | T7 |
| Random-field Ising model, Imry-Ma argument | T7 |
| Random constraint satisfaction, K-SAT threshold | T7 |
| Gardner transition (mean-field glasses) | T7 |
| Transfer matrix method | T8 |
| Onsager's solution of the 2D Ising model | T8 |
| Yang-Baxter equation, vertex models | T8 |
| Bethe ansatz, Heisenberg chain spectrum | T8 |
| Lieb-Liniger gas, thermodynamic Bethe ansatz | T8 |
| Zamolodchikov's E8 theory | T8 |
| Tracy-Widom distributions in KPZ growth, KPZ fixed point | T8 |
| Generalized Gibbs ensemble, generalized hydrodynamics | T8 |
| Maxwell's demon, Szilard engine | T9 |
| Stochastic energetics, entropy production on trajectories | T9 |
| Landauer's principle and its experimental tests | T9 |
| Sagawa-Ueda relations (information and feedback) | T9 |
| Thermodynamic uncertainty relations | T9 |
| Molecular motors as stochastic machines | T9 |
| Active Brownian and run-and-tumble particles | T10 |
| Motility-induced phase separation | T10 |
| Vicsek model, Toner-Tu theory of flocking | T10 |
| Active nematics, active turbulence | T10 |
| Odd elasticity, non-reciprocal phase transitions | T10 |
| Hopfield model, associative memory | T11 |
| Boltzmann machines, restricted Boltzmann machines | T11 |
| Gardner capacity of the perceptron | T11 |
| Teacher-student learning curves | T11 |
| Approximate message passing and state evolution | T11 |
| Double descent, neural tangent kernel (physics view) | T11 |
| Diffusion models as nonequilibrium processes | T11 |

## Proposed changes

Applied to the catalogue on 2026-12-17: item 2. Item 1 needs no change. Item 3 (T12 Network Science) is held until the review of the shelf.

1. **Split between T5 and T9.** No change to the catalogue. Both volumes treat fluctuation theorems. The Jarzynski equality, the Crooks theorem and the Evans-Searles and Gallavotti-Cohen theorems are homed in T5, where they follow from the stochastic dynamics. T9 recalls them, and homes the trajectory definitions of heat and entropy, Landauer's principle, information and feedback, and the thermodynamic uncertainty relations.
2. **Math 3.0 prerequisites.** Several research and graduate volumes use a Math 3.0 volume in most chapters, and the catalogue lists none. Proposal: T4 math3 [math3:C19], T7 math3 [math3:P8], T8 math3 [math3:P13], T9 math3 [math3:P5] and T11 math3 [math3:C12]. These do not change the physics graph.
3. **Networks at research level.** The research home of Networks is thin: T11 treats networks of neurons, and B13 treats social and economic networks. If the review of the shelf finds that no research volume leads to the research front of network science itself (inference of network structure, higher-order networks, network dynamics), the proposal is a research volume T12 Network Science, prereqs [T6], about 380 pages, physh ["Networks", "Interdisciplinary Physics"]. Until then, T6 carries the modern topics in its last chapters.
