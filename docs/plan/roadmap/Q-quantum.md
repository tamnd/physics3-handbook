# Shelf Q: Quantum physics and quantum information

Shelf Q holds quantum physics: the experiments that forced the quantum theory, the theory itself, atoms and molecules, light in its quantum form, open systems, cold atoms, and quantum information and technology. It has 15 volumes in three levels. Five undergraduate volumes form the quantum path of a degree: Q1 Modern Physics in year 1, Q2 Quantum Mechanics in year 2, Q3 Advanced Quantum Mechanics in year 3, and Q4 Atomic and Molecular Physics and Q5 Quantum Information and Computation in year 4. Four graduate volumes (Q6 to Q9) give the standard graduate subjects of quantum optics, open systems, quantum gases and quantum communication. Six research volumes (Q10 to Q15) reach the fields that moved fast from 2010 to 2026: error correction below threshold, quantum algorithms and advantage, optical and nuclear clocks, quantum hardware, quantum simulation, and the foundations. Every volume analyses real data. Q1 starts from the published data of the historic experiments and from lines in the NIST Atomic Spectra Database. The research volumes end with the experiments of 2024 to 2026 and their open questions. Shelf C (C-condensed-matter.md) shares many topics with this shelf: superconducting circuits, Majorana devices, spin liquids, many-body dynamics and tensor networks. The concept homes at the end of each file say which volume owns which topic.

## Summary

| Code | Title | Level | Year | Prerequisites | Pages | Milestone |
| --- | --- | --- | --- | --- | --- | --- |
| Q1 | Modern Physics | undergraduate | 1 | M2, E1 | 380 | Planck's constant and the hydrogen lines from real data |
| Q2 | Quantum Mechanics | undergraduate | 2 | Q1 | 500 | Hydrogen solved, with perturbation theory |
| Q3 | Advanced Quantum Mechanics | undergraduate | 3 | Q2, F4 | 500 | Spontaneous emission from the quantized field |
| Q4 | Atomic and Molecular Physics | undergraduate | 4 | Q3 | 420 | Fine and hyperfine structure against measured lines |
| Q5 | Quantum Information and Computation | undergraduate | 4 | Q2 | 450 | Shor's algorithm and a first error-correcting code |
| Q6 | Quantum Optics | graduate | | Q4, E3 | 450 | Jaynes-Cummings model and photon statistics |
| Q7 | Open Quantum Systems | graduate | | Q3, Q5, T2 | 400 | Lindblad equation and decoherence |
| Q8 | Quantum Gases and Ultracold Atoms | graduate | | Q4, T2 | 420 | Superfluid to Mott insulator transition |
| Q9 | Quantum Communication and Cryptography | graduate | | Q5 | 360 | A security proof of BB84 with finite keys |
| Q10 | Quantum Error Correction and Fault Tolerance | research | | Q7 | 420 | Surface code below threshold |
| Q11 | Quantum Algorithms and Complexity | research | | Q5 | 400 | BQP and the evidence for quantum advantage |
| Q12 | Quantum Metrology, Sensing and Clocks | research | | Q6, Q7 | 400 | Optical clocks at 10⁻¹⁸ and the thorium nuclear clock |
| Q13 | Quantum Computing Hardware | research | | Q6, Q10 | 420 | The error budget of a real processor |
| Q14 | Quantum Simulation | research | | Q8, Q10 | 380 | Analogue and digital simulation and their limits |
| Q15 | Foundations of Quantum Mechanics | research | | Q7 | 380 | Loophole-free Bell tests and no-go theorems |

Totals: 15 volumes, 6,280 pages. Undergraduate: 5 volumes, 2,250 pages (year 1: 1 volume, 380 pages; year 2: 1 volume, 500 pages; year 3: 1 volume, 500 pages; year 4: 2 volumes, 870 pages). Graduate: 4 volumes, 1,630 pages. Research: 6 volumes, 2,400 pages.

## Undergraduate

### Q1 Modern Physics

```yaml
code: Q1
title: Modern Physics
slug: modern-physics
shelf: Q
level: undergraduate
year: 1
prereqs: [M2, E1]
math3: []
pages: 380
physh: ["Atomic, Molecular & Optical", "General Physics"]
status: planned
```

**Why read it.** Around 1900 a few careful measurements broke classical physics. In this volume you take the published data of those experiments, fit them yourself, and see why physicists had to accept quanta of light, a small heavy nucleus, discrete atomic levels, spin and matter waves. You also measure Planck's constant at home with LEDs.

**Milestone.** You get Planck's constant from Millikan's photoelectric data and from your own LED measurement and compare both with the exact SI value h = 6.62607015 × 10⁻³⁴ J s. You also predict the Balmer lines of hydrogen from the Bohr model with the reduced mass and match the NIST Atomic Spectra Database wavelengths to four significant figures.

**Chapters.** 1 The problems of 1900: what classical physics predicts for heat radiation, atoms and light, and where the predictions fail; 2 Energy and momentum of light and fast particles: the minimum of relativity that this volume needs, E² = (pc)² + (mc²)² and E = pc for light, with the full theory left to R1; 3 Heat radiation and Planck's law: the ultraviolet catastrophe, Planck's quanta, and a fit of the cosmic microwave background spectrum; 4 The photoelectric effect: Einstein's equation and Millikan's 1916 measurement of h/e; 5 X-rays and the Compton effect: Bragg's law and the shift of scattered X-rays as a collision of a photon and an electron; 6 The nucleus: Rutherford scattering, the 1/sin⁴(θ/2) law, and the size of the nucleus; 7 Radioactivity and the decay law: exponential decay, half-lives and Poisson counting statistics; 8 The hydrogen spectrum and the Bohr model: the Balmer and Rydberg formulas, the Rydberg constant, and the reduced mass; 9 Levels seen in collisions: the Franck-Hertz experiment and the 4.9 V spacing in mercury; 10 Space quantization: the Stern-Gerlach experiment with silver atoms and the first sign of spin; 11 Matter waves: de Broglie's relation and electron diffraction by Davisson and Germer; 12 Wave packets and the uncertainty relation: what Fourier analysis says about position and momentum; 13 The Schrödinger equation, a first look: the particle in a box and the step to Q2.

**Experiments.** Home: Planck's constant from the turn-on voltages of red, green, blue and violet LEDs, read with an Arduino or ESP32 and a resistor network; a spectrometer from a phone camera and a DVD grating, calibrated on the mercury lines of a fluorescent lamp (404.7, 435.8 and 546.1 nm) taken from the NIST Atomic Spectra Database; sodium D lines from table salt in a gas flame; laser pointer diffraction on a hair and on a CD track as an optical analogue of electron diffraction; the temperature of an incandescent filament from its brightness and an IR thermometer; background radiation counts with a Geiger counter kit, to test Poisson statistics. Historic data: Millikan's stopping potentials for sodium (Physical Review 7, 355, 1916); Franck and Hertz's current curve for mercury (1914); the Gerlach and Stern photograph of the split silver beam (1922); Davisson and Germer's intensity peak at 50° for 54 eV electrons on nickel (Physical Review 30, 705, 1927); Compton's shifted X-ray lines (Physical Review 21, 483, 1923); the Geiger and Marsden angular counts (1913); the hydrogen Balmer and Lyman lines from the NIST Atomic Spectra Database; the COBE FIRAS spectrum of the cosmic microwave background from NASA LAMBDA; half-lives from the NNDC NuDat database.

**Simulations.** `millikan`: a least-squares line through Millikan's stopping potentials; the slope must agree with the exact h/e = 4.135667696 × 10⁻¹⁵ V s within the fit error. `planck`: a fit of Planck's law to the FIRAS spectrum; it must return T near 2.725 K, and the integral of the curve must give the Stefan-Boltzmann law. `rutherford`: a Monte Carlo of alpha particles in a Coulomb field; energy and angular momentum stay constant, and the counts follow 1/sin⁴(θ/2). `balmer`: Bohr levels with the reduced mass and the refractive index of air; the program prints the difference from each NIST line. `franckhertz`: a model of electrons that lose 4.9 eV in inelastic collisions; the current peaks must repeat every 4.9 V. `davisson`: the grating condition for the surface rows of nickel; the peak must fall near 50° at 54 eV. `sterngerlach`: classical trajectories in a field gradient against the two-spot pattern of spin one half. `wavepacket`: a free Gaussian packet; its width must follow the exact formula. `decay`: random decays; the mean and the variance of the counts must agree.

**Sources.** Krane, *Modern Physics* (4th edition, 2019); Eisberg and Resnick, *Quantum Physics of Atoms, Molecules, Solids, Nuclei, and Particles* (2nd edition, 1985); Feynman, Leighton and Sands, *The Feynman Lectures on Physics*, volume III (1965).

**Lean.** Physlib has Planck's law (`Physlib/QuantumMechanics/Blackbody`), the constant h (`PlanckConstant`), and the Bohr levels of hydrogen with the Rydberg formula and the Lyman, Balmer and Paschen series and their limits (`Physlib/QuantumMechanics/Hydrogen/Rydberg`). The `Physlib/Units` part checks the dimensions of E = hν, λ = h/p and the Bohr radius. Mathlib proves ζ(4) = π⁴/90, which gives the Stefan-Boltzmann constant from Planck's law, and the Gaussian integrals of chapter 12. The Rutherford cross section and the data fits have little support: they need classical scattering and statistics that neither library states.

**Links.** Math 3.0: math3:N1 Calculus, math3:N2 Multivariable Calculus, math3:A1 Linear Algebra, math3:P2 Statistics. Opens: Q2 Quantum Mechanics, A2 Stars; prepares R1 Special Relativity, which gives the full theory behind chapter 2.

### Q2 Quantum Mechanics

```yaml
code: Q2
title: Quantum Mechanics
slug: quantum-mechanics
shelf: Q
level: undergraduate
year: 2
prereqs: [Q1]
math3: [math3:A2]
pages: 500
physh: ["Atomic, Molecular & Optical", "Quantum Information, Science & Technology"]
status: planned
```

**Why read it.** Q1 showed you that the world is quantum. This volume gives you the theory: states in a Hilbert space, observables as operators, and the Schrödinger equation. You solve the problems that every later volume uses, from the harmonic oscillator to the hydrogen atom, and you learn the approximation methods that work when no exact solution exists.

**Milestone.** The hydrogen atom solved exactly, with its degeneracy and its wave functions, and the first-order corrections from perturbation theory, compared with the measured Balmer lines in the NIST Atomic Spectra Database.

**Chapters.** 1 The wave function and its meaning: the Born rule, normalization and expectation values; 2 The time-independent Schrödinger equation: stationary states, the infinite well and the finite well; 3 Scattering and tunnelling in one dimension: steps, barriers, transmission, and alpha decay; 4 The harmonic oscillator: the analytic solution and the ladder operators; 5 The formalism: Hilbert space, Hermitian operators, the spectral theorem in finite dimensions, and Dirac notation; 6 Commutators and uncertainty: the Robertson relation and its proof; 7 Three dimensions and angular momentum: spherical harmonics and the algebra of L; 8 The hydrogen atom: the radial equation, the levels and the degeneracy; 9 Spin one half: Pauli matrices, the Stern-Gerlach experiment again, and precession in a magnetic field; 10 Identical particles: symmetric and antisymmetric states, the Pauli principle, and the periodic table; 11 Time-independent perturbation theory: non-degenerate and degenerate cases, and the Stark effect; 12 The variational method and the WKB approximation: the helium ground state and tunnelling rates; 13 Time-dependent perturbation theory: two-level systems, Rabi oscillations and Fermi's golden rule.

**Experiments.** Home: Malus's law and the three-polarizer experiment with a laser pointer and the light sensor of a phone in phyphox, as the model of a two-state system; double-slit interference with a laser pointer and a razor-blade slit pair; tunnelling of light (frustrated total internal reflection) between two glass prisms. Historic data: the single-electron double-slit pattern of Tonomura and colleagues (American Journal of Physics 57, 117, 1989); the C60 interference of Arndt and colleagues (Nature 401, 680, 1999); the Geiger-Nuttall relation from half-lives and alpha energies in NNDC NuDat; the hydrogen and helium lines from the NIST Atomic Spectra Database, for the variational estimate of the helium ground state.

**Simulations.** `wells`: the finite square well by shooting and by matrix diagonalization; both must agree and reach the infinite-well limit. `tunnel`: the transmission through a rectangular barrier; it must equal the exact formula. `oscillator`: the harmonic oscillator on a grid; the levels must be (n + 1/2)ħω. `hydrogen`: the radial equation solved numerically; the levels must follow 1/n². `spin`: spin precession and Rabi oscillations; the probabilities must stay between 0 and 1 and sum to 1. `helium`: a variational estimate of the helium ground state against the measured ionization energies. `wkb`: WKB tunnelling rates against the exact result for alpha decay. `splitop`: a split-operator solver for wave packets; it must conserve the norm.

**Sources.** Griffiths and Schroeter, *Introduction to Quantum Mechanics* (3rd edition, 2018); Shankar, *Principles of Quantum Mechanics* (2nd edition, 1994); Cohen-Tannoudji, Diu and Laloë, *Quantum Mechanics*, volumes 1 and 2 (1977).

**Lean.** Strong support. Physlib has the one-dimensional harmonic oscillator with its eigenfunctions, completeness, ladder operators and number operator (`Physlib/QuantumMechanics/HarmonicOscillator`), the infinite square well, the free particle, the rectangular barrier and the Pöschl-Teller potential, the position and momentum operators with their commutation relations, angular momentum in three dimensions, and the Robertson and Robertson-Schrödinger uncertainty relations (`Physlib/QuantumMechanics/Operators/Uncertainty`). Physlib states the d-dimensional hydrogen Hamiltonian and the Laplace-Runge-Lenz vector; PhyslibAlpha adds the hydrogen eigenfunctions, the degeneracy and the radial quantization. Mathlib gives the spectral theorem for self-adjoint operators in finite dimensions and for compact operators. The units checks use `Physlib/Units`.

**Links.** Math 3.0: math3:A2 Advanced Linear Algebra, math3:N4 Ordinary Differential Equations, math3:N8 Fourier Analysis, math3:C14 Quantum Mechanics. Opens: Q3 Advanced Quantum Mechanics, Q5 Quantum Information and Computation, T2 Statistical Mechanics, H1 Nuclear and Particle Physics.

### Q3 Advanced Quantum Mechanics

```yaml
code: Q3
title: Advanced Quantum Mechanics
slug: advanced-quantum-mechanics
shelf: Q
level: undergraduate
year: 3
prereqs: [Q2, F4]
math3: []
pages: 500
physh: ["Atomic, Molecular & Optical", "Particles & Fields"]
status: planned
```

**Why read it.** Q2 solved single particles. This volume gives you the tools of modern quantum physics: symmetry and group theory, mixed states, the path integral, geometric phases, scattering, many particles in second quantization, and the quantized electromagnetic field. With them you can derive why an excited atom decays and read graduate texts in any field.

**Milestone.** The rate of spontaneous emission of hydrogen 2p to 1s, derived from the quantized field and Fermi's golden rule, and checked against the transition probability in the NIST Atomic Spectra Database.

**Chapters.** 1 Symmetry in quantum mechanics: unitary and antiunitary operators, Wigner's theorem, parity and time reversal; 2 Rotations and angular momentum: SU(2), the addition of angular momenta and Clebsch-Gordan coefficients; 3 Tensor operators: the Wigner-Eckart theorem and selection rules; 4 Mixed states: the density operator, partial trace and entropy; 5 The path integral: propagators, the classical limit, and the harmonic oscillator; 6 Geometric phases: Berry's phase and the Aharonov-Bohm effect; 7 Scattering theory: the Lippmann-Schwinger equation, the Born approximation, partial waves and resonances; 8 Identical particles in second quantization: Fock space, creation and annihilation operators, bosons and fermions; 9 The quantized electromagnetic field: modes, photons and the vacuum; 10 Light and matter: absorption, stimulated and spontaneous emission, and the Einstein coefficients; 11 Relativistic quantum mechanics: the Klein-Gordon and Dirac equations and the spin of the electron; 12 The hydrogen atom from the Dirac equation: fine structure, and why the Lamb shift needs quantum field theory.

**Experiments.** Home: the Pancharatnam geometric phase of light with a laser pointer, polarizers and wave plates; the Rayleigh scattering of a laser beam in milky water as a model of cross sections. Historic data: the Aharonov-Bohm effect with shielded toroidal magnets (Tonomura and colleagues, 1986); the gravity-induced phase in neutron interferometry by Colella, Overhauser and Werner (Physical Review Letters 34, 1472, 1975); the Berry phase of light in a helical fibre by Tomita and Chiao (Physical Review Letters 57, 937, 1986); the Lamb and Retherford microwave measurement (Physical Review 72, 241, 1947); transition probabilities from the NIST Atomic Spectra Database.

**Simulations.** `cg`: Clebsch-Gordan coefficients by recursion; they must be orthogonal and match tables. `berry`: Berry's phase of a spin in a slowly rotating field; it must equal half the solid angle. `pathint`: a Monte Carlo path integral for the harmonic oscillator in imaginary time; the ground energy must be ħω/2. `born`: Born and partial-wave cross sections for a Yukawa potential; they must agree at high energy. `fock`: second quantization of a few fermions; the anticommutation relations must hold on every state. `emission`: the 2p lifetime of hydrogen from the dipole matrix element; it must match the NIST transition rate. `dirac`: the Dirac energy levels of hydrogen; the fine-structure splitting must agree with the formula to order α⁴.

**Sources.** Sakurai and Napolitano, *Modern Quantum Mechanics* (3rd edition, 2020); Schwabl, *Advanced Quantum Mechanics* (4th edition, 2008); Weinberg, *Lectures on Quantum Mechanics* (2nd edition, 2015).

**Lean.** Partial support. PhyslibAlpha has Clebsch-Gordan coefficients, the 3j, 6j and 9j symbols, the Wigner-Eckart theorem, selection rules, spin-orbit coupling and the projection theorem (`PhyslibAlpha/QuantumMechanics/AngularMomentum`), and the first-order fine-structure shift of hydrogen. Physlib has the density operator and tensor products of Hilbert spaces (`Physlib/QuantumMechanics/HilbertSpaces`), and the Pöschl-Teller scattering problem. The QuantumInfo library has partial trace and von Neumann entropy. Mathlib has Lie groups and the special unitary group. The path integral, scattering theory in general and the quantized field have little support: their rigorous forms need measure theory on path spaces and unbounded operators that are not yet formal.

**Links.** Math 3.0: math3:A3 Groups, math3:A9 Lie Algebras, math3:G12 Lie Groups, math3:N5 Complex Analysis, math3:N12 Spectral Theory. Opens: Q4 Atomic and Molecular Physics, Q7 Open Quantum Systems, C1 Solid State Physics, H2 Quantum Field Theory, H5 Nuclear Physics, E6 Lasers and Photonics, A5 Radiative Processes in Astrophysics, F13 Philosophy of Physics.

### Q4 Atomic and Molecular Physics

```yaml
code: Q4
title: Atomic and Molecular Physics
slug: atomic-and-molecular-physics
shelf: Q
level: undergraduate
year: 4
prereqs: [Q3]
math3: []
pages: 420
physh: ["Atomic, Molecular & Optical"]
status: planned
```

**Why read it.** Atoms and molecules are the best-measured objects in physics. This volume explains their spectra line by line: fine and hyperfine structure, the Zeeman and Stark effects, the Lamb shift, and the rotation and vibration of molecules. You also learn how lasers cool atoms and how a caesium clock defines the second.

**Milestone.** You compute the fine and hyperfine structure of hydrogen and the alkali atoms and the rotation-vibration bands of a diatomic molecule, and you match them with the NIST Atomic Spectra Database and HITRAN line lists.

**Chapters.** 1 Hydrogen in full: fine structure, the Lamb shift and the 21 cm hyperfine line; 2 Helium and exchange: singlet and triplet levels; 3 Many-electron atoms: the central field, Hartree-Fock, and LS and jj coupling; 4 The alkali atoms: quantum defects and the sodium D lines; 5 Atoms in fields: the Zeeman effect, the Paschen-Back regime and the Stark effect; 6 Hyperfine structure and nuclear spin: the caesium ground state and the definition of the second; 7 Transitions and line shapes: selection rules, natural, Doppler and collisional widths; 8 Laser spectroscopy: saturated absorption and two-photon spectroscopy of hydrogen 1S to 2S; 9 Laser cooling and trapping: the scattering force, optical molasses, the Doppler limit and the magneto-optical trap; 10 The Born-Oppenheimer approximation and the chemical bond: H2⁺ and H2; 11 Molecular spectra: rotation, vibration and the Franck-Condon principle; 12 The proton radius puzzle: how hydrogen and muonic hydrogen spectroscopy measure the size of the proton.

**Experiments.** Home: the sodium D doublet (589.0 and 589.6 nm) from salt in a flame, resolved with a DVD-grating phone spectrometer; the absorption bands of the atmosphere in the solar spectrum; the infrared absorption of CO2 seen with a cheap NDIR sensor on an ESP32. Teaching laboratory: saturated absorption of rubidium with a diode laser. Historic and modern data: NIST Atomic Spectra Database lines and levels for H, He, Na, Rb and Cs; HITRAN line lists for CO2 and H2O; infrared and ultraviolet spectra from the NIST Chemistry WebBook; the hydrogen 1S to 2S frequency of Parthey and colleagues (Physical Review Letters 107, 203001, 2011); the muonic hydrogen Lamb shift of Pohl and colleagues (Nature 466, 213, 2010); the hydrogen Lamb shift of Bezginov and colleagues (Science 365, 1007, 2019); CODATA 2022 constants.

**Simulations.** `finestructure`: the Dirac and Lamb terms of hydrogen n = 2; the result must match the NIST levels. `zeeman`: the Breit-Rabi formula for the alkali ground states; the weak and strong field limits must agree with the Landé and Paschen-Back results. `hartree`: a Hartree-Fock solver for helium and lithium; the energies must approach the measured ionization energies. `lineshape`: Voigt profiles fitted to HITRAN CO2 lines at different pressures. `molasses`: a one-dimensional laser cooling Monte Carlo; the temperature must settle at the Doppler limit. `diatomic`: the Morse oscillator and a rigid rotor; the band must reproduce HITRAN line positions. `h2plus`: the H2⁺ bonding curve by the linear combination of atomic orbitals.

**Sources.** Foot, *Atomic Physics* (2005); Bransden and Joachain, *Physics of Atoms and Molecules* (2nd edition, 2003); Budker, Kimball and DeMille, *Atomic Physics: An Exploration through Problems and Solutions* (2nd edition, 2008); Herzberg, *Molecular Spectra and Molecular Structure* (1950).

**Lean.** Partial support. PhyslibAlpha has the hydrogen fine structure at first order, with the 2s1/2 and 2p1/2 levels degenerate as the Dirac theory says, angular momentum coupling, spin-orbit coupling and the projection theorem used for Landé g factors. Physlib has the Bohr levels and the Rydberg series. The Lamb shift, Hartree-Fock and molecular theory have little support: they need quantum electrodynamics and many-electron numerics that no Lean library states.

**Links.** Math 3.0: math3:A8 Representations of Finite Groups, math3:N23 Special Functions, Asymptotics and Approximation, math3:C1 Numerical Analysis. Opens: Q6 Quantum Optics, Q8 Quantum Gases and Ultracold Atoms, B7 Chemical Physics, E13 Attosecond and Strong-Field Physics.

### Q5 Quantum Information and Computation

```yaml
code: Q5
title: Quantum Information and Computation
slug: quantum-information-and-computation
shelf: Q
level: undergraduate
year: 4
prereqs: [Q2]
math3: []
pages: 450
physh: ["Quantum Information, Science & Technology"]
status: planned
```

**Why read it.** Entanglement is a resource. This volume teaches you to use it: qubits and circuits, Bell inequalities, teleportation, quantum key distribution, the algorithms of Grover and Shor, and the first codes that protect quantum information. You also run real circuits on cloud quantum hardware and compare the output with your own simulator.

**Milestone.** Shor's algorithm for factoring, with the quantum Fourier transform and phase estimation proved correct, and the three-qubit and nine-qubit codes that correct one error.

**Chapters.** 1 Qubits and the Bloch sphere: pure and mixed states of one qubit; 2 Quantum circuits: gates, universality and measurement; 3 Entanglement: Schmidt decomposition and the partial trace; 4 Bell inequalities: CHSH, the Tsirelson bound, and the experiments of Clauser and Aspect; 5 No-cloning, teleportation and dense coding; 6 Quantum key distribution: the BB84 and E91 protocols and the idea of security; 7 Quantum query algorithms: Deutsch-Jozsa, Bernstein-Vazirani and Simon; 8 Grover search and its optimality; 9 The quantum Fourier transform and phase estimation; 10 Shor's algorithm: order finding and factoring; 11 Quantum channels and noise: bit flip, phase flip, depolarizing and amplitude damping; 12 Quantum error correction: the three-qubit code, Shor's code and the stabilizer formalism; 13 Quantum entropy: von Neumann entropy and the Holevo bound.

**Experiments.** Home: the BB84 protocol as a classical analogue with a laser pointer, polarizers and the light sensor of a phone in phyphox; an eavesdropper who measures in the wrong basis raises the error rate. Cloud hardware: Bell states, teleportation and Grover search on the IBM Quantum open plan, with the measured counts compared against the ideal and noisy simulations. Historic data: Freedman and Clauser (Physical Review Letters 28, 938, 1972); Aspect, Grangier and Roger (Physical Review Letters 49, 91, 1982) and Aspect, Dalibard and Roger (Physical Review Letters 49, 1804, 1982); the loophole-free Bell test of Hensen and colleagues (Nature 526, 682, 2015). The 2022 Nobel Prize in Physics went to Aspect, Clauser and Zeilinger "for experiments with entangled photons, establishing the violation of Bell inequalities and pioneering quantum information science".

**Simulations.** `statevec`: a state-vector simulator in Go; it must keep the norm and reproduce known circuits. `chsh`: CHSH values for the Bell state; the maximum must be 2√2. `bb84`: a key distribution with an intercept-resend attacker; the error rate must be 25 percent. `grover`: Grover search on n qubits; the success probability must peak near (π/4)√N iterations. `shor`: order finding for N = 15 and N = 21 on the simulator; the factors must come out. `codes`: the three-qubit and Shor codes under random Pauli errors; one error must always be corrected. `hardware`: compares counts from the IBM runs with the simulator with and without a noise model.

**Sources.** Nielsen and Chuang, *Quantum Computation and Quantum Information* (10th anniversary edition, 2010); Mermin, *Quantum Computer Science* (2007); Preskill, *Lecture Notes for Physics 229* (Caltech, from 1998); Wilde, *Quantum Information Theory* (2nd edition, 2017).

**Lean.** Good support. Physlib has the qubit with the Hadamard, Pauli and phase gates and Pauli channels (`Physlib/QuantumMechanics/HilbertSpaces/Qubit`), the density operator and tensor products. The QuantumInfo library has mixed and pure states, entanglement, POVMs, CPTP channels, the Bloch sphere, fidelity and trace distance, von Neumann entropy, the data processing inequality and strong subadditivity (`QuantumInfo/States`, `QuantumInfo/Channels`, `QuantumInfo/Entropy`). Mathlib has the discrete Fourier transform on finite groups and the number theory behind order finding. The correctness of Shor's algorithm as a whole is not yet formal.

**Links.** Math 3.0: math3:A2 Advanced Linear Algebra, math3:P1 Probability, math3:P5 Information Theory, math3:C38 Quantum Computation. Opens: Q7 Open Quantum Systems, Q9 Quantum Communication and Cryptography, Q11 Quantum Algorithms and Complexity, C14 Tensor Networks and Many-Body Numerics, T9 Stochastic Thermodynamics and the Physics of Information, B14 The Physics of Computing.

## Graduate

### Q6 Quantum Optics

```yaml
code: Q6
title: Quantum Optics
slug: quantum-optics
shelf: Q
level: graduate
prereqs: [Q4, E3]
math3: []
pages: 450
physh: ["Atomic, Molecular & Optical", "Quantum Information, Science & Technology"]
status: planned
state: 2026-12
```

**Why read it.** Light is made of photons, but most light does not show it. This volume teaches you how to tell a laser from a lamp and from a single-photon source by the statistics of clicks, how to squeeze the noise of light below the vacuum level, and how a single atom and a single photon exchange energy in a cavity.

**Milestone.** The Jaynes-Cummings model solved, with vacuum Rabi oscillations and the collapse and revival of a coherent state, and the second-order correlation g⁽²⁾(0) that separates thermal, coherent and antibunched light.

**Chapters.** 1 Quantization of the field in a cavity and in free space; 2 Coherent and thermal states: the Glauber-Sudarshan P function, the Wigner function and the Husimi Q function; 3 Optical coherence: first-order and second-order correlation functions and the Hanbury Brown and Twiss experiment; 4 Photon counting: bunching, antibunching and the Mandel Q parameter; 5 Beam splitters and interference: the Hong-Ou-Mandel effect; 6 Squeezed light: generation, homodyne detection and noise below the vacuum level; 7 Nonlinear optics: down-conversion and entangled photon pairs; 8 The two-level atom in a field: the optical Bloch equations and resonance fluorescence; 9 Cavity quantum electrodynamics: the Jaynes-Cummings model, strong coupling and the Purcell effect; 10 Circuit quantum electrodynamics: the same physics with microwave photons and superconducting qubits; 11 Cavity optomechanics: radiation pressure, sideband cooling and the motional ground state; 12 Quantum optics in measurement: squeezed light in gravitational wave detectors.

**Experiments.** The Hanbury Brown and Twiss correlation of starlight (Nature 177, 27, 1956); photon antibunching in resonance fluorescence by Kimble, Dagenais and Mandel (Physical Review Letters 39, 691, 1977); the Hong-Ou-Mandel dip (Physical Review Letters 59, 2044, 1987); quantum jumps of photons in a cavity by Gleyzes and colleagues (Nature 446, 297, 2007); ground-state cooling of mechanical oscillators by Teufel and colleagues (Nature 475, 359, 2011) and Chan and colleagues (Nature 478, 89, 2011); frequency-dependent squeezing in LIGO by Ganapathy and colleagues (Physical Review X 13, 041021, 2023). LIGO strain data are open at the Gravitational Wave Open Science Center.

**Simulations.** `wigner`: Wigner functions of Fock, coherent, cat and squeezed states; the marginals must be the quadrature distributions. `g2`: photon statistics from thermal, coherent and single-photon sources with simulated detectors; g⁽²⁾(0) must be 2, 1 and 0. `hom`: two photons on a beam splitter; the coincidence rate must vanish at zero delay. `jc`: the Jaynes-Cummings model in a truncated Fock space; the collapse and revival times must match the analytic estimate. `bloch`: optical Bloch equations; the Mollow triplet must appear in strong driving. `optomech`: sideband cooling rate equations; the final phonon number must match the quantum limit.

**Recent research.** Frequency-dependent squeezing reduced quantum noise across the LIGO band in the fourth observing run (Ganapathy and colleagues, Physical Review X, 2023). Optomechanics reached the motional ground state in 2011 (Teufel and colleagues; Chan and colleagues) and later entangled mechanical modes. Circuit quantum electrodynamics became the main platform for superconducting qubits (see Q13). The 2012 Nobel Prize in Physics went to Haroche and Wineland for methods to measure and control single quantum systems. Open: deterministic, indistinguishable single-photon sources at high rate; photonic gates without postselection; quantum noise limits of the next gravitational wave detectors.

**Sources.** Walls and Milburn, *Quantum Optics* (2nd edition, 2008); Gerry and Knight, *Introductory Quantum Optics* (2005); Haroche and Raimond, *Exploring the Quantum* (2006); Aspelmeyer, Kippenberg and Marquardt, "Cavity optomechanics", Reviews of Modern Physics 86, 1391 (2014).

**Lean.** Little support. Physlib has the harmonic oscillator with ladder operators, which gives the number states of one mode, and a polarization module in `Physlib/Optics`. Coherent states, phase-space distributions and infinite-mode fields are not formal; they need unbounded operators on Fock space, which Physlib only begins to treat in `Physlib/QuantumMechanics/Operators/Unbounded`. Units checks work through `Physlib/Units`.

**Links.** Math 3.0: math3:N8 Fourier Analysis, math3:P4 Stochastic Processes, math3:N7 Functional Analysis. Opens: Q12 Quantum Metrology, Sensing and Clocks, Q13 Quantum Computing Hardware.

### Q7 Open Quantum Systems

```yaml
code: Q7
title: Open Quantum Systems
slug: open-quantum-systems
shelf: Q
level: graduate
prereqs: [Q3, Q5, T2]
math3: []
pages: 400
physh: ["Quantum Information, Science & Technology", "Statistical Physics & Thermodynamics"]
status: planned
state: 2026-12
```

**Why read it.** No quantum system is alone. This volume shows you how an environment turns superpositions into mixtures, how to write the equations of motion of a system that leaks energy and information, and how a large circuit can still tunnel as one quantum object. It is the theory behind every quantum device and every claim of decoherence.

**Milestone.** The Lindblad form of a quantum Markov semigroup, derived from a system coupled to a bath in the Born-Markov limit, and the Caldeira-Leggett rate of macroscopic quantum tunnelling compared with the Berkeley Josephson junction data of 1985.

**Chapters.** 1 Quantum channels: Kraus operators, Stinespring dilation and complete positivity; 2 Quantum dynamical semigroups: the Lindblad and Gorini-Kossakowski-Sudarshan theorem; 3 The Born-Markov master equation: system, bath and correlation times; 4 Damped harmonic oscillator and spontaneous emission as open systems; 5 The Caldeira-Leggett model and quantum Brownian motion; 6 The spin-boson model: coherent and incoherent dynamics of a two-level system; 7 Decoherence: pointer states, einselection, and decoherence times; 8 Quantum trajectories: unravellings, quantum jumps and continuous measurement; 9 Non-Markovian dynamics: memory, measures of non-Markovianity and the time-convolutionless method; 10 Quantum measurement and the quantum Zeno effect; 11 Macroscopic quantum tunnelling: the current-biased Josephson junction and the 2025 Nobel Prize; 12 Engineering the environment: reservoir engineering and dissipative state preparation.

**Experiments.** Macroscopic quantum tunnelling and energy quantization in a current-biased Josephson junction by Devoret, Martinis and Clarke (Physical Review Letters 55, 1908, 1985) and Martinis, Devoret and Clarke (Physical Review Letters 55, 1543, 1985). The 2025 Nobel Prize in Physics went to Clarke, Devoret and Martinis "for the discovery of macroscopic quantum mechanical tunnelling and energy quantisation in an electric circuit". Decoherence of a field cat state by Brune and colleagues (Physical Review Letters 77, 4887, 1996); decoherence of fullerenes by collisions with gas by Hornberger and colleagues (2003); quantum jumps caught and reversed in flight by Minev and colleagues (Nature 570, 200, 2019).

**Simulations.** `lindblad`: a Lindblad integrator in Go; the density matrix must stay positive with trace 1. `kraus`: amplitude and phase damping channels; the Kraus and Lindblad forms must agree. `trajectories`: quantum jump unravelling; the average over trajectories must equal the Lindblad solution. `spinboson`: the spin-boson model with an ohmic bath; the dynamics must turn incoherent at the expected coupling. `mqt`: the escape rate of a Josephson junction from the WKB formula with Caldeira-Leggett damping; the crossover temperature must match the 1985 data. `zeno`: repeated measurements slow the decay; the rate must follow the Zeno formula.

**Recent research.** Minev and colleagues (Nature, 2019) showed that a quantum jump has a predictable, coherent course that can be reversed. Dissipative cat qubits use engineered two-photon loss to suppress bit flips; the AWS Ocelot chip of Putterman and colleagues (Nature 638, 927, 2025) concatenated such bosonic qubits with a repetition code. The Nobel Prize of 2025 honoured the 1984 to 1985 Berkeley experiments that showed a macroscopic circuit as one quantum object. Open: models of correlated and non-Markovian noise in large processors; the thermodynamic cost of error correction (see T9).

**Sources.** Breuer and Petruccione, *The Theory of Open Quantum Systems* (2002); Gardiner and Zoller, *Quantum Noise* (3rd edition, 2004); Weiss, *Quantum Dissipative Systems* (4th edition, 2012); Wiseman and Milburn, *Quantum Measurement and Control* (2009).

**Lean.** Good support for the finite-dimensional theory. The QuantumInfo library has CPTP channels and their dual maps; PhyslibAlpha has the Stinespring dilation. Mathlib has the matrix exponential, which gives the semigroup of a Lindblad generator in finite dimensions. The Lindblad theorem itself, the Born-Markov limit and the infinite baths of the Caldeira-Leggett model have little support: they need operator semigroups on infinite-dimensional spaces and limits that are not formal.

**Links.** Math 3.0: math3:N14 Operator Algebras, math3:P4 Stochastic Processes, math3:A17 Matrix Analysis. Opens: Q10 Quantum Error Correction and Fault Tolerance, Q12 Quantum Metrology, Sensing and Clocks, Q15 Foundations of Quantum Mechanics, C8 Mesoscopic Physics and Quantum Transport, C15 Quantum Dynamics out of Equilibrium.

### Q8 Quantum Gases and Ultracold Atoms

```yaml
code: Q8
title: Quantum Gases and Ultracold Atoms
slug: quantum-gases-and-ultracold-atoms
shelf: Q
level: graduate
prereqs: [Q4, T2]
math3: []
pages: 420
physh: ["Atomic, Molecular & Optical", "Condensed Matter, Materials & Applied Physics"]
status: planned
state: 2026-12
```

**Why read it.** At a millionth of a kelvin, atoms behave as one wave. This volume takes you from laser cooling to Bose-Einstein condensates, degenerate Fermi gases and atoms in optical lattices. These are the cleanest many-body systems in physics, and you learn to read the images that show them atom by atom.

**Milestone.** The superfluid to Mott insulator transition of bosons in an optical lattice, from the Bose-Hubbard model in mean-field theory, compared with the experiment of Greiner and colleagues (Nature 415, 39, 2002).

**Chapters.** 1 Cooling and trapping: evaporative cooling, magnetic and optical traps; 2 Bose-Einstein condensation of an ideal gas in a trap: the critical temperature and the condensate fraction; 3 The Gross-Pitaevskii equation: the Thomas-Fermi limit and collective modes; 4 Superfluidity: vortices, the Landau criterion and Bogoliubov excitations; 5 Interactions: scattering length and Feshbach resonances; 6 Degenerate Fermi gases and the BEC-BCS crossover: unitarity and the fermion pair condensate; 7 Optical lattices: band structure and the Bose-Hubbard model; 8 The superfluid to Mott insulator transition; 9 Quantum gas microscopes: single-site imaging of bosons and fermions; 10 The Fermi-Hubbard model with atoms: antiferromagnetic order; 11 Low dimensions: one-dimensional gases and the quantum Newton's cradle; 12 Dipolar gases and supersolids.

**Experiments.** The first condensates by Anderson and colleagues (Science 269, 198, 1995) and Davis and colleagues (Physical Review Letters 75, 3969, 1995); the degenerate Fermi gas of DeMarco and Jin (Science 285, 1703, 1999); the fermionic condensate of Regal, Greiner and Jin (Physical Review Letters 92, 040403, 2004); vortex lattices in a strongly interacting Fermi gas by Zwierlein and colleagues (Nature 435, 1047, 2005); the quantum Newton's cradle of Kinoshita, Wenger and Weiss (Nature 440, 900, 2006); the quantum gas microscope of Bakr and colleagues (Nature 462, 74, 2009); a condensate in orbit on the International Space Station by Aveline and colleagues (Nature 582, 193, 2020).

**Simulations.** `gpe`: a split-step Gross-Pitaevskii solver in two dimensions; it must conserve norm and energy and reach the Thomas-Fermi profile. `vortex`: vortex nucleation in a rotating trap. `bogoliubov`: the Bogoliubov spectrum; it must turn from phonons to free particles at the healing length. `bosehubbard`: mean-field and exact diagonalization of the Bose-Hubbard model; the Mott lobe boundary must match the known critical value. `fermigas`: the density profile of an ideal trapped Fermi gas. `tof`: time-of-flight images from a lattice; the interference peaks must vanish in the Mott phase.

**Recent research.** Mazurenko and colleagues (Nature 545, 462, 2017) saw long-range antiferromagnetic order in the Fermi-Hubbard model with a quantum gas microscope. In 2019 three groups observed supersolid states in dipolar quantum gases: Tanzi and colleagues (Physical Review Letters 122, 130405), Böttcher and colleagues (Physical Review X 9, 011051) and Chomaz and colleagues (Physical Review X 9, 021012). Aveline and colleagues (Nature, 2020) made a condensate in orbit. Ultracold atoms are a platform for quantum simulation and computing (Q14 and Q13). Open: the doped Fermi-Hubbard model at temperatures low enough to settle the question of d-wave pairing; cooling fermions in lattices further.

**Sources.** Pethick and Smith, *Bose-Einstein Condensation in Dilute Gases* (2nd edition, 2008); Pitaevskii and Stringari, *Bose-Einstein Condensation and Superfluidity* (2016); Bloch, Dalibard and Zwerger, "Many-body physics with ultracold gases", Reviews of Modern Physics 80, 885 (2008).

**Lean.** Little support. Physlib has the microcanonical ideal gas and the canonical ensemble (`Physlib/StatisticalMechanics`), which give the classical starting point. Bose-Einstein condensation in a trap, the Gross-Pitaevskii equation and the Hubbard models are not formal. The rigorous derivation of the Gross-Pitaevskii equation exists in the mathematical literature but not in Lean.

**Links.** Math 3.0: math3:N9 Partial Differential Equations, math3:C19 Statistical Mechanics, math3:C39 Quantum Many-Body Systems. Opens: Q14 Quantum Simulation.

### Q9 Quantum Communication and Cryptography

```yaml
code: Q9
title: Quantum Communication and Cryptography
slug: quantum-communication-and-cryptography
shelf: Q
level: graduate
prereqs: [Q5]
math3: []
pages: 360
physh: ["Quantum Information, Science & Technology"]
status: planned
state: 2026-12
```

**Why read it.** Quantum mechanics lets two people share a secret key whose security rests on physics. This volume shows you exactly what that claim means, where real devices break it, and how protocols close the gaps. You also see why the world is moving to post-quantum cryptography at the same time.

**Milestone.** A security proof of BB84 against general attacks with finite keys, using the entropic uncertainty relation, and the key rate of a decoy-state system over a real fibre.

**Chapters.** 1 Classical cryptography and its limits: one-time pads, public keys, and what Shor's algorithm breaks; 2 Quantum key distribution protocols: BB84, E91 and B92; 3 Entropy and security: min-entropy, privacy amplification and the leftover hash lemma; 4 Security proofs: the entropic uncertainty relation and finite-key analysis; 5 Practical sources: weak lasers, the photon-number-splitting attack and decoy states; 6 Detector attacks and measurement-device-independent QKD; 7 Twin-field QKD and long distances; 8 Device-independent QKD: security from a Bell violation; 9 Free-space and satellite links; 10 Quantum repeaters: entanglement swapping, purification and memories; 11 Quantum networks: multi-node entanglement and the quantum internet; 12 Post-quantum cryptography: lattice-based schemes and the NIST standards.

**Experiments.** Detector blinding attacks by Lydersen and colleagues (Nature Photonics 4, 686, 2010); satellite QKD from Micius by Liao and colleagues (Nature 549, 43, 2017) and satellite entanglement distribution by Yin and colleagues (Science 356, 1140, 2017); twin-field QKD proposed by Lucamarini and colleagues (Nature 557, 400, 2018); memory-enhanced communication with silicon-vacancy centres by Bhaskar and colleagues (Nature 580, 60, 2020); the three-node network of Pompili and colleagues (Science 372, 259, 2021); device-independent QKD by Nadlinger and colleagues (Nature 607, 682, 2022) and Zhang and colleagues (Nature 609, 687, 2022).

**Simulations.** `bb84finite`: the key rate of BB84 against block length; it must approach the asymptotic rate. `decoy`: decoy-state estimates of the single-photon yield; the bounds must contain the true value in simulation. `twinfield`: key rate against distance; the rate must scale as the square root of the channel transmission. `diqkd`: the key rate from the CHSH value. `repeater`: an entanglement-swapping chain with memories; the rate must beat direct transmission past a crossover distance. `privacyamp`: Toeplitz hashing of a raw key; the output must pass statistical tests.

**Recent research.** Liao and colleagues (2017) ran QKD from the Micius satellite to the ground. Twin-field QKD (Lucamarini and colleagues, 2018) has a key rate that scales as the square root of the channel transmission, so it can pass the repeaterless bound. Device-independent QKD worked for the first time in 2022 with trapped ions (Nadlinger and colleagues) and neutral atoms (Zhang and colleagues), at very short distances. Pompili and colleagues (2021) ran a three-node quantum network. NIST published the first post-quantum standards, FIPS 203, 204 and 205, in August 2024. Open: repeaters that beat direct transmission over real distances; device-independent QKD at useful rates; certification of deployed systems.

**Sources.** Scarani and colleagues, "The security of practical quantum key distribution", Reviews of Modern Physics 81, 1301 (2009); Pirandola and colleagues, "Advances in quantum cryptography", Advances in Optics and Photonics 12, 1012 (2020); Wehner, Elkouss and Hanson, "Quantum internet: a vision for the road ahead", Science 362, eaam9288 (2018).

**Lean.** Partial support. The QuantumInfo library has von Neumann and relative entropy, the data processing inequality, hypothesis testing and quantum Stein's lemma, which are the core of the entropy arguments. Mathlib has finite fields and some probability. The full composable security proof of a protocol is not formal; that would be a substantial new project.

**Links.** Math 3.0: math3:C9 Cryptography, math3:P5 Information Theory, math3:D5 Coding Theory. Opens: no physics volume takes Q9 as a direct prerequisite; its results feed Q13 and X7.

## Research

### Q10 Quantum Error Correction and Fault Tolerance

```yaml
code: Q10
title: Quantum Error Correction and Fault Tolerance
slug: quantum-error-correction-and-fault-tolerance
shelf: Q
level: research
prereqs: [Q7]
math3: []
pages: 420
physh: ["Quantum Information, Science & Technology"]
status: planned
state: 2026-12
```

**Why read it.** A quantum computer is useful only if its errors can be suppressed faster than they arise. This volume shows you how: stabilizer codes, the threshold theorem, the surface code and its decoders, and the new codes that need fewer qubits. It ends with the experiments of 2024 and 2025, where logical qubits finally got better as the codes grew.

**Milestone.** Surface code memory below threshold: the logical error per cycle falls by a factor Λ = 2.14 ± 0.02 each time the code distance rises by two, up to distance 7 on 101 qubits of Google's Willow processor (Google Quantum AI, Nature 638, 920, 2025).

**Chapters.** 1 Stabilizer codes and the Knill-Laflamme conditions; 2 CSS codes and the link to classical codes; 3 Fault tolerance and the threshold theorem: concatenation and the error model; 4 The toric and surface codes: homology, logical operators and the threshold; 5 Decoders: minimum-weight perfect matching, union-find and belief propagation, and real-time decoding; 6 Logical gates: transversal gates, lattice surgery and the Eastin-Knill theorem; 7 Magic states: distillation and cultivation; 8 Quantum LDPC codes: hypergraph products, good codes and the bivariate bicycle codes; 9 Color codes and other topological codes; 10 Bosonic codes: cat, GKP and binomial codes; 11 Correlated errors, leakage and cosmic rays; 12 Experiments: below-threshold memories in superconducting, neutral-atom and trapped-ion processors; 13 Resource estimates: what fault-tolerant algorithms cost in qubits and time.

**Experiments.** Google Quantum AI, surface code below threshold (Nature 638, 920, 2025; arXiv 2408.13687): distance 7 with a logical error of 0.143 percent per cycle, a logical lifetime 2.4 ± 0.3 times that of the best physical qubit, and real-time decoding at distance 5 with 63 µs latency at a 1.1 µs cycle; repetition codes up to distance 29 hit a floor set by rare correlated errors about once an hour. Lacroix and colleagues, the color code on a superconducting processor (Nature 645, 614, 2025). Bluvstein and colleagues, 48 logical qubits on a reconfigurable neutral-atom array (Nature 626, 58, 2024), and a fault-tolerant neutral-atom architecture with below-threshold operation on up to 448 atoms (Nature 649, 39, 2026). Logical qubits with trapped ions by Microsoft and Quantinuum (Paetznick and colleagues, arXiv 2404.02280, 2024). Putterman and colleagues, concatenated bosonic cat qubits (Nature 638, 927, 2025).

**Simulations.** `stabilizer`: a Gottesman-Knill tableau simulator in Go; it must agree with the state-vector simulator of Q5 on small circuits. `surface`: a surface code memory with circuit-level noise; the logical error must fall with distance below the threshold and rise above it. `matching`: a minimum-weight perfect matching decoder; it must reach the published threshold near 1 percent for circuit noise within the error bars. `unionfind`: the union-find decoder against matching; it must be faster with a small loss of threshold. `lambda`: fits Λ to logical error rates at distances 3, 5 and 7. `bb`: a bivariate bicycle code with a belief-propagation decoder. `magic`: 15-to-1 distillation; the output error must scale as 35p³.

**Recent research.** Google Quantum AI (Nature, 2025) showed below-threshold surface code memory with Λ = 2.14 on the Willow processor. Bluvstein and colleagues (Nature, 2024) ran 48 logical qubits with 228 logical two-qubit gates on 280 atoms, and in 2025 (Nature, 2026) showed a fault-tolerant architecture below threshold on up to 448 atoms. Paetznick and colleagues (2024) with Quantinuum, and Reichardt and colleagues (arXiv 2411.11822, 2024) with Atom Computing, showed logical qubits with lower error than physical ones. Panteleev and Kalachev (2021) found asymptotically good quantum LDPC codes. Bravyi and colleagues (Nature 627, 778, 2024) proposed bivariate bicycle codes with a high threshold and low overhead. Gidney, Shutty and Jones (arXiv 2409.17595, 2024) introduced magic state cultivation. Quantinuum reported 48 error-corrected logical qubits in an [[80,48,4]] code on its Helios processor (arXiv 2602.22211, 2026), with postselection. Open: logical error rates of 10⁻¹⁰ and below; fast decoders for LDPC codes; correlated errors at scale; a universal logical gate set below threshold.

**Sources.** Gottesman, *Stabilizer Codes and Quantum Error Correction* (PhD thesis, Caltech, 1997); Dennis, Kitaev, Landahl and Preskill, "Topological quantum memory", Journal of Mathematical Physics 43, 4452 (2002); Fowler, Mariantoni, Martinis and Cleland, "Surface codes: towards practical large-scale quantum computation", Physical Review A 86, 032324 (2012); Lidar and Brun (editors), *Quantum Error Correction* (2013).

**Lean.** Partial support. Mathlib has linear codes over finite fields, Hamming distance (`Mathlib/InformationTheory/Hamming.lean`) and the homology of chain complexes, which is the algebra of CSS codes. The QuantumInfo library has channels and Pauli operators for qubits; Physlib has Pauli channels. The threshold theorem and decoders have little support: the threshold proof needs a probabilistic counting argument over fault paths that is not formal.

**Links.** Math 3.0: math3:D5 Coding Theory, math3:G5 Algebraic Topology, math3:D3 Graph Theory, math3:D22 Spectral Graph Theory and Expanders, math3:C38 Quantum Computation. Opens: Q13 Quantum Computing Hardware, Q14 Quantum Simulation, X3 Quantum Information in Gravity and Many-Body Physics.

### Q11 Quantum Algorithms and Complexity

```yaml
code: Q11
title: Quantum Algorithms and Complexity
slug: quantum-algorithms-and-complexity
shelf: Q
level: research
prereqs: [Q5]
math3: [math3:D14]
pages: 400
physh: ["Quantum Information, Science & Technology"]
status: planned
state: 2026-12
```

**Why read it.** Which problems does a quantum computer solve faster, and how sure is the evidence? This volume gives you the complexity theory of quantum computation and the algorithms that matter, and it teaches you to judge claims of quantum advantage: the experiment, the classical simulation that answers it, and the evidence that remains.

**Milestone.** BQP placed among the classical classes, with the oracle separation of Raz and Tal, and an honest scorecard of the quantum advantage experiments from 2019 to 2025 with their classical rebuttals.

**Chapters.** 1 Quantum circuits and BQP: uniform families, BQP in PP, and oracle results; 2 Query complexity: the polynomial and adversary methods; 3 Hidden subgroup problems: Shor, discrete logarithm, and where the method stops; 4 Amplitude amplification, quantum walks and search; 5 Hamiltonian simulation: Trotter formulas, qubitization and their error bounds; 6 Linear algebra: the HHL algorithm, its caveats, and dequantization; 7 Variational algorithms: VQE and QAOA, and barren plateaus; 8 QMA and the local Hamiltonian problem; 9 Sampling and advantage: random circuits, boson sampling and their complexity arguments; 10 Verification: interactive proofs, Mahadev's protocol and MIP* = RE; 11 Optimization: decoded quantum interferometry and what it promises; 12 Cryptanalysis: resource estimates for factoring and the threat to RSA.

**Experiments.** Arute and colleagues, random circuit sampling on Sycamore (Nature 574, 505, 2019); Zhong and colleagues, Gaussian boson sampling on Jiuzhang (Science 370, 1460, 2020); Madsen and colleagues, Borealis (Nature 606, 75, 2022); Kim and colleagues at IBM, "utility" on 127 qubits (Nature 618, 500, 2023), answered by tensor network simulation by Tindall and colleagues (PRX Quantum 5, 010308, 2024); King and colleagues, D-Wave quantum annealing beyond classical simulation (Science 388, 199, 2025); Google Quantum AI, out-of-time-order correlators on 65 qubits of Willow (Abanin and colleagues, Nature, 2025, arXiv 2506.10191), with a classical cost that is an estimate only.

**Simulations.** `trotter`: Trotter error for a spin chain against the commutator bounds of Childs and colleagues (Physical Review X 11, 011020, 2021); the measured error must sit below the bound. `qwalk`: a continuous-time quantum walk on a glued-trees graph. `vqe`: VQE for H2 on the simulator; the energy must reach the exact value. `qaoa`: QAOA for MaxCut on random graphs, compared with the Goemans-Williamson ratio. `xeb`: linear cross-entropy benchmarking on simulated random circuits with noise. `bosonsample`: permanents and boson sampling for small sizes. `rsa`: a calculator for the resource estimates of factoring.

**Recent research.** Raz and Tal (2018) gave an oracle relative to which BQP is not in the polynomial hierarchy. Mahadev (2018) showed classical verification of quantum computation under cryptographic assumptions. Tang (2019) dequantized recommendation systems. Ji, Natarajan, Vidick, Wright and Yuen (2020) proved MIP* = RE. Yamakawa and Zhandry (2022) gave verifiable quantum advantage without structure. Regev (arXiv 2308.06572, 2023) gave a new factoring circuit. Gidney (arXiv 2505.15917, 2025) estimated that RSA-2048 needs fewer than a million noisy qubits in under a week. Jordan and colleagues (Nature 646, 831, 2025) introduced decoded quantum interferometry for optimization. Open: a useful quantum advantage that is verified and survives classical attack; the power of noisy devices without error correction; problems in chemistry and materials where the speedup is proven.

**Sources.** Nielsen and Chuang (2010); Kitaev, Shen and Vyalyi, *Classical and Quantum Computation* (2002); Watrous, *The Theory of Quantum Information* (2018); Childs, *Lecture Notes on Quantum Algorithms* (University of Maryland, from 2011).

**Lean.** Little support. Mathlib has computability and the definitions of Turing machines, and some complexity concepts, but no class P or BQP with its theory. The QuantumInfo library and Physlib give qubits and channels, not circuits as complexity objects. The algebraic steps of algorithms (the quantum Fourier transform as a unitary matrix) can be checked in Mathlib.

**Links.** Math 3.0: math3:D14 Computational Complexity, math3:C38 Quantum Computation, math3:C4 Optimization, math3:C9 Cryptography. Opens: no physics volume takes Q11 as a direct prerequisite; Q13 and Q14 use its estimates.

### Q12 Quantum Metrology, Sensing and Clocks

```yaml
code: Q12
title: Quantum Metrology, Sensing and Clocks
slug: quantum-metrology-sensing-and-clocks
shelf: Q
level: research
prereqs: [Q6, Q7]
math3: []
pages: 400
physh: ["Atomic, Molecular & Optical", "Quantum Information, Science & Technology"]
status: planned
state: 2026-12
```

**Why read it.** The best measurements in science are quantum measurements. This volume shows you the limits on precision that quantum mechanics sets, how entanglement and squeezing beat the standard quantum limit, and how optical clocks reached 10⁻¹⁸ and will redefine the second. It ends with the first nuclear clock transition, found in thorium-229 in 2024.

**Milestone.** The quantum Cramér-Rao bound and the Heisenberg limit, and the error budget of an optical lattice clock at the 10⁻¹⁸ level, as in the JILA strontium clock of Aeppli and colleagues (Physical Review Letters 133, 023401, 2024).

**Chapters.** 1 Parameter estimation: Fisher information, the Cramér-Rao bound and the quantum Fisher information; 2 The standard quantum limit and the Heisenberg limit; 3 Squeezed and entangled probes: spin squeezing and NOON states, and the effect of noise; 4 Atomic clocks: Ramsey spectroscopy, the caesium standard and the SI second; 5 Optical lattice clocks and ion clocks: magic wavelengths, systematic shifts and the error budget; 6 Frequency combs and clock comparisons; 7 Redefining the second: the CIPM roadmap and the criteria; 8 The thorium-229 nuclear clock; 9 Atom interferometry: gravimetry, the fine-structure constant and tests of gravity; 10 Magnetometry: NV centres, atomic vapour and SQUIDs; 11 Clocks as sensors: geodesy, gravitational redshift and searches for new physics; 12 Fundamental constants: the electron magnetic moment and the fine-structure constant.

**Experiments.** Aeppli and colleagues, a strontium lattice clock with 8.1 × 10⁻¹⁹ systematic uncertainty (Physical Review Letters 133, 023401, 2024); Marshall and colleagues, an aluminium ion clock with 5.5 × 10⁻¹⁹ (Physical Review Letters 135, 033201, 2025); Bothwell and colleagues, the gravitational redshift across a millimetre-scale atomic sample (Nature 602, 420, 2022); the Boulder Atomic Clock Optical Network frequency ratios (Nature 591, 564, 2021); Tiedau and colleagues, laser excitation of the thorium-229 nuclear transition in CaF2 at 148.3821(5) nm (Physical Review Letters 132, 182501, 2024); Elwell and colleagues, the same in LiSrAlF6 (Physical Review Letters 133, 013201, 2024); Zhang and colleagues, a frequency ratio of the thorium transition to the strontium clock, 4.707072615078(5) (Nature 633, 63, 2024); Morel and colleagues, the fine-structure constant to 81 parts per trillion (Nature 588, 61, 2020); Parker and colleagues (Science 360, 191, 2018); Fan and colleagues, the electron magnetic moment (Physical Review Letters 130, 071801, 2023). Open data: BIPM Circular T for international time; CODATA 2022 constants.

**Simulations.** `fisher`: classical and quantum Fisher information for Ramsey interferometry; the bound must be reached by maximum likelihood with many shots. `squeeze`: one-axis twisting; the squeezing parameter must follow the Kitagawa-Ueda result. `ramsey`: a Ramsey clock with noise; the Allan deviation must fall as one over the square root of time for white frequency noise. `allan`: Allan deviation of Circular T clock data. `redshift`: the fractional frequency shift per centimetre of height, 1.1 × 10⁻¹⁸. `thorium`: converts the measured thorium frequency into wavelength and energy; it must reproduce 148.38 nm and 8.356 eV.

**Recent research.** Optical clocks passed 10⁻¹⁸: Aeppli and colleagues (2024) and Marshall and colleagues (2025). Bothwell and colleagues (Nature, 2022) resolved the gravitational redshift within one atomic sample. The 27th CGPM (2022) approved a roadmap toward a new definition of the second; the 28th CGPM (October 2026) adopted a resolution on the future definition, with two options (one optical transition, or a weighted mean of several), toward a decision at the 29th CGPM in 2030. The same meeting adopted a resolution for a continuous UTC with no leap seconds. Three groups excited the thorium-229 nuclear transition with lasers in 2024: Tiedau and colleagues (PTB and TU Wien), Elwell and colleagues (UCLA), and Zhang and colleagues (JILA with TU Wien). A 2026 study measured the frequency reproducibility of solid-state thorium-229 clocks (Nature 650, 72, 2026). Open: a nuclear clock that beats atomic clocks; the choice among the options for the second; entanglement-enhanced clocks at the best stability.

**Sources.** Giovannetti, Lloyd and Maccone, "Advances in quantum metrology", Nature Photonics 5, 222 (2011); Ludlow, Boyd, Ye, Peik and Schmidt, "Optical atomic clocks", Reviews of Modern Physics 87, 637 (2015); Degen, Reinhard and Cappellaro, "Quantum sensing", Reviews of Modern Physics 89, 035002 (2017); Pezzè, Smerzi, Oberthaler, Schmied and Treutlein, "Quantum metrology with nonclassical states of atomic ensembles", Reviews of Modern Physics 90, 035005 (2018).

**Lean.** Partial support. `Physlib/Units` checks the dimensions of every shift and the SI definitions of the units. The QuantumInfo library has fidelity and trace distance, from which the quantum Fisher information can be built. Mathlib has the Cramér-Rao setting in part through probability and measure. Clock error budgets and atomic physics have little support.

**Links.** Math 3.0: math3:P2 Statistics, math3:P3 Probability Theory, math3:A17 Matrix Analysis. Opens: H19 Precision Tests of the Standard Model, X5 The Dark Sector across Physics.

### Q13 Quantum Computing Hardware

```yaml
code: Q13
title: Quantum Computing Hardware
slug: quantum-computing-hardware
shelf: Q
level: research
prereqs: [Q6, Q10]
math3: []
pages: 420
physh: ["Quantum Information, Science & Technology", "Condensed Matter, Materials & Applied Physics"]
status: planned
state: 2026-12
```

**Why read it.** Five physical platforms compete to build a quantum computer. This volume shows you how each one stores a qubit, makes gates and reads out results, what limits its fidelity, and how to read a hardware claim. You learn to build an error budget and to judge a press release against the paper.

**Milestone.** The error budget of a real processor: coherence, gate, readout and leakage errors, and crosstalk, combined into the logical error rate of a surface code, compared with the published Willow data.

**Chapters.** 1 What a qubit needs: the DiVincenzo criteria and the error budget; 2 Superconducting circuits: the transmon, its charge dispersion and its anharmonicity; 3 Gates and readout in circuit QED: cross-resonance, tunable couplers and dispersive readout; 4 Materials and loss: two-level systems, quasiparticles and radiation; 5 Trapped ions: hyperfine and optical qubits, Mølmer-Sørensen gates and shuttling; 6 Neutral atoms: tweezers, Rydberg blockade and reconfigurable arrays; 7 Spin qubits in silicon: quantum dots, donors and valley physics; 8 Photonic quantum computing: single-photon sources, fusion and loss; 9 Bosonic qubits: cat and GKP qubits in cavities; 10 Topological qubits: Majorana proposals and the state of the evidence (recall C8); 11 Control, cryogenics and wiring at scale; 12 Benchmarks: randomized benchmarking, cross-entropy and logical benchmarks.

**Experiments.** The transmon of Koch and colleagues (Physical Review A 76, 042319, 2007); silicon two-qubit gates above 99 percent fidelity by Xue and colleagues (Nature 601, 343, 2022), Noiri and colleagues (Nature 601, 338, 2022) and Mądzik and colleagues (Nature 601, 348, 2022); Manetsch and colleagues, a tweezer array of 6,100 atomic qubits (Nature 647, 60, 2025); Google's Willow processor with 105 qubits (Nature 638, 920, 2025); Quantinuum's Helios trapped-ion processor with 98 barium-137 qubits and 99.921 percent two-qubit fidelity, launched in November 2025; Putterman and colleagues, AWS Ocelot cat qubits (Nature 638, 927, 2025); Microsoft's interferometric parity measurement in InAs-Al devices (Nature 638, 651, 2025). Open hardware: the IBM Quantum open plan gives public access to processors and their calibration data.

**Simulations.** `transmon`: the transmon spectrum from the Cooper-pair box Hamiltonian; charge dispersion must fall exponentially with EJ/EC. `coupler`: a two-transmon CZ gate with a tunable coupler; the leakage must stay small for a smooth pulse. `ms`: a Mølmer-Sørensen gate with motional modes; the spin-motion entanglement must close at the gate time. `blockade`: Rydberg blockade for two atoms; the doubly excited population must vanish at short distance. `rb`: randomized benchmarking on simulated noisy gates; the decay must give the average gate error. `budget`: combines measured error rates into a surface code logical error and compares with Q10.

**Recent research.** Google Quantum AI (Nature, 2025) ran surface codes below threshold on Willow. Manetsch and colleagues (Nature, 2025) trapped 6,100 coherent atomic qubits. Quantinuum launched Helios in November 2025, with 98 ion qubits and 99.921 percent two-qubit gate fidelity. Putterman and colleagues (Nature, 2025) built a hardware-efficient code from bosonic cat qubits. Microsoft announced its Majorana 1 chip on 19 February 2025 with a Nature paper on interferometric parity measurement; the editors noted that the paper does not show evidence of Majorana zero modes. A Matters Arising by Legg (Nature 654, E22, 2026) questioned the topological gap protocol; Microsoft's reply (Nature 654, E27, 2026) acknowledged an error in the analysis code and stated that the parity data stand. A 2018 Microsoft-affiliated Nature paper on quantized Majorana conductance was retracted in 2021. Open: whether any device has shown a topological qubit; the wiring and cooling of a million qubits; the best platform for fault tolerance.

**Sources.** Krantz and colleagues, "A quantum engineer's guide to superconducting qubits", Applied Physics Reviews 6, 021318 (2019); Kjaergaard and colleagues, "Superconducting qubits: current state of play", Annual Review of Condensed Matter Physics 11, 369 (2020); Bruzewicz, Chiaverini, McConnell and Sage, "Trapped-ion quantum computing: progress and challenges", Applied Physics Reviews 6, 021314 (2019); Saffman, Walker and Mølmer, "Quantum information with Rydberg atoms", Reviews of Modern Physics 82, 2313 (2010).

**Lean.** Little support. Physlib has the harmonic oscillator, which is the start of the transmon, and qubit gates; PhyslibAlpha has qubit gate identities. Circuit quantization, device physics and noise models are not formal. `Physlib/Units` checks dimensions of circuit parameters.

**Links.** Math 3.0: math3:N4 Ordinary Differential Equations, math3:C3 Numerical Linear Algebra, math3:P2 Statistics. Opens: X7 Quantum Materials for Quantum Technology.

### Q14 Quantum Simulation

```yaml
code: Q14
title: Quantum Simulation
slug: quantum-simulation
shelf: Q
level: research
prereqs: [Q8, Q10]
math3: []
pages: 380
physh: ["Quantum Information, Science & Technology", "Atomic, Molecular & Optical", "Condensed Matter, Materials & Applied Physics"]
status: planned
state: 2026-12
```

**Why read it.** Feynman proposed in 1982 that quantum systems simulate quantum systems best. This volume shows you how far that idea has come: analogue simulators with atoms, ions and circuits, digital simulation with gates, and the problems in materials, chemistry and high-energy physics where they may beat classical computers. You also learn to test a simulator when no classical computer can check it.

**Milestone.** A digital simulation of a lattice model with a Trotter error bound and an analogue simulation of the same model, compared on sizes where exact numerics still work, and the methods that certify a simulator beyond those sizes.

**Chapters.** 1 Feynman's argument and Lloyd's theorem; 2 Analogue simulators: Hubbard models with cold atoms, spin models with ions, and Rydberg arrays; 3 Digital simulation: Trotter formulas, error bounds and advanced methods; 4 Preparing ground states: adiabatic preparation, phase estimation and variational methods; 5 Quantum chemistry: second quantization, active spaces and resource estimates for FeMoco; 6 Lattice gauge theories: the Schwinger model and beyond; 7 Dynamics: quenches, thermalization and many-body scars on simulators; 8 Topological states on simulators: the toric code and spin liquids on Rydberg arrays; 9 Quantum annealing as simulation; 10 Verification and benchmarking: cross-checks, Loschmidt echoes and classical shadows; 11 The classical competition: tensor networks, Monte Carlo and their reach; 12 Error mitigation and early fault-tolerant simulation.

**Experiments.** Greiner and colleagues (2002) and Mazurenko and colleagues (2017) for Hubbard physics with atoms (see Q8); Bernien and colleagues, a 51-atom Rydberg simulator (Nature 551, 579, 2017); Martinez and colleagues, a digital simulation of the Schwinger model with ions (Nature 534, 516, 2016); Ebadi and colleagues, 256 atoms (Nature 595, 227, 2021); Semeghini and colleagues, a toric code spin liquid in a Rydberg array (Science 374, 1242, 2021) and Satzinger and colleagues, the toric code state on a superconducting processor (Science 374, 1237, 2021); Kim and colleagues (Nature 618, 500, 2023) and the tensor network answer of Tindall and colleagues (2024); King and colleagues, D-Wave annealing of spin glass dynamics (Science 388, 199, 2025).

**Simulations.** `trotter2d`: Trotter simulation of the transverse-field Ising model; the error must match the commutator bound in scaling. `rydberg`: the Rydberg chain with blockade; the Z2 ordered phase and the scar revivals of Bernien and colleagues must appear. `schwinger`: the lattice Schwinger model with a few sites; particle-antiparticle production must match exact diagonalization. `vqechem`: VQE for LiH with a small active space. `shadows`: classical shadows; the estimate of a few observables must converge with the predicted number of samples. `mitigation`: zero-noise extrapolation on a simulated noisy circuit.

**Recent research.** Bernien and colleagues (2017) and Ebadi and colleagues (2021) scaled Rydberg simulators to hundreds of atoms. Turner and colleagues (Nature Physics, 2018) explained the revivals as quantum many-body scars. Semeghini and colleagues and Satzinger and colleagues (Science, 2021) prepared topologically ordered states. Kim and colleagues (2023) claimed useful results on 127 qubits; Tindall and colleagues (2024) reproduced them with tensor networks. King and colleagues (2025) reported annealer dynamics beyond classical simulation. Google Quantum AI (Abanin and colleagues, Nature, 2025) measured second-order out-of-time-order correlators on 65 qubits. Reiher and colleagues (PNAS 114, 7555, 2017) estimated the cost of simulating FeMoco. Open: a simulation result of scientific value that no classical method can reproduce, and that the community accepts as verified.

**Sources.** Georgescu, Ashhab and Nori, "Quantum simulation", Reviews of Modern Physics 86, 153 (2014); Bloch, Dalibard and Nascimbène, "Quantum simulations with ultracold quantum gases", Nature Physics 8, 267 (2012); Lloyd, "Universal quantum simulators", Science 273, 1073 (1996).

**Lean.** Little support. Mathlib has the matrix exponential and the Lie product formula for matrices is within reach, which covers the first-order Trotter step in finite dimensions. Physlib has lattice models only as a placeholder (`Physlib/CondensedMatter/LatticeModels`) and PhyslibAlpha has the Ising model on graphs. Gauge theories and chemistry Hamiltonians are not formal.

**Links.** Math 3.0: math3:A17 Matrix Analysis, math3:C3 Numerical Linear Algebra, math3:C39 Quantum Many-Body Systems. Opens: no physics volume takes Q14 as a direct prerequisite; it links to C14 and C15.

### Q15 Foundations of Quantum Mechanics

```yaml
code: Q15
title: Foundations of Quantum Mechanics
slug: foundations-of-quantum-mechanics
shelf: Q
level: research
prereqs: [Q7]
math3: []
pages: 380
physh: ["Quantum Information, Science & Technology", "General Physics"]
status: planned
state: 2026-12
```

**Why read it.** Quantum mechanics works, but physicists still disagree on what it says about the world. This volume gives you the theorems that limit the options (Bell, Kochen-Specker, PBR, and the Wigner's friend results), the experiments that test them, and the proposals that would change the theory, from collapse models to gravity-induced entanglement.

**Milestone.** Bell's theorem and the loophole-free tests of 2015, with the full statistical analysis of the Delft data, and the PBR theorem that rules out ψ-epistemic models of a certain class.

**Chapters.** 1 The measurement problem and its standard forms; 2 Einstein, Podolsky and Rosen and Bell's theorem; 3 Loopholes and the loophole-free tests; 4 Contextuality: the Kochen-Specker theorem and its tests; 5 Ontological models and the PBR theorem; 6 Interpretations: Copenhagen, many worlds, Bohmian mechanics and QBism; 7 Decoherence and the classical world: what it explains and what it does not; 8 Wigner's friend and the extended no-go theorems; 9 Collapse models: GRW and CSL, and their experimental bounds; 10 Macroscopic superpositions: molecule interferometry and Leggett-Garg tests; 11 Quantum mechanics and gravity: proposals to test gravity-induced entanglement; 12 Reconstructions: quantum theory from axioms, and why complex numbers are needed.

**Experiments.** Hensen and colleagues, Delft (Nature 526, 682, 2015); Giustina and colleagues, Vienna (Physical Review Letters 115, 250401, 2015); Shalm and colleagues, NIST (Physical Review Letters 115, 250402, 2015); the BIG Bell Test with human random choices (Nature 557, 212, 2018); Fein and colleagues, interference of molecules above 25 kDa (Nature Physics 15, 1242, 2019); Bong and colleagues, a strong no-go theorem on Wigner's friend tested with photons (Nature Physics 16, 1199, 2020); Donadi and colleagues, an underground test of gravity-related collapse (Nature Physics 17, 74, 2021).

**Simulations.** `bell`: a Bell test with detector efficiency and timing; the CHSH value must fall to 2 below the efficiency threshold. `pvalue`: the hypothesis test of the Delft analysis on simulated runs. `ks`: a search for Kochen-Specker sets in three dimensions; the Peres 33 vectors must fail every non-contextual assignment. `bohm`: Bohmian trajectories through a double slit; the density must follow |ψ|². `csl`: the CSL heating rate against the bounds from experiments. `friend`: the Frauchiger-Renner scenario in a state-vector simulator.

**Recent research.** The 2015 loophole-free tests (Hensen, Giustina, Shalm and colleagues) closed the locality and detection loopholes together. The 2022 Nobel Prize in Physics honoured Aspect, Clauser and Zeilinger. Pusey, Barrett and Rudolph (Nature Physics 8, 475, 2012) proved the PBR theorem. Frauchiger and Renner (Nature Communications 9, 2018) and Bong and colleagues (2020) sharpened the Wigner's friend puzzle. Renou and colleagues (Nature 600, 625, 2021) showed that real-number quantum theory can be ruled out by experiment in a network scenario. Donadi and colleagues (2021) ruled out the simplest Diósi-Penrose model. Bose and colleagues and Marletto and Vedral (Physical Review Letters 119, 240401 and 240402, 2017) proposed tests of gravity-induced entanglement. Open: an experiment that shows or rules out quantum behaviour of gravity; tighter bounds on collapse models; whether the measurement problem has an empirical answer.

**Sources.** Bell, *Speakable and Unspeakable in Quantum Mechanics* (2nd edition, 2004); Maudlin, *Philosophy of Physics: Quantum Theory* (2019); Brunner, Cavalcanti, Pironio, Scarani and Wehner, "Bell nonlocality", Reviews of Modern Physics 86, 419 (2014); Bassi, Lochan, Satin, Singh and Ulbricht, "Models of wave-function collapse", Reviews of Modern Physics 85, 471 (2013).

**Lean.** Partial support. PhyslibAlpha has ontological models and the PBR theorem (`PhyslibAlpha/QuantumMechanics/Foundations`). The CHSH inequality and the Tsirelson bound are finite-dimensional statements that Mathlib can prove. The QuantumInfo library has states and measurements. Interpretations, collapse models and the statistical analysis of experiments have little support.

**Links.** Math 3.0: math3:A2 Advanced Linear Algebra, math3:P2 Statistics, math3:N14 Operator Algebras. Opens: X9 Open Problems of Physics in 2026; it links to F13 Philosophy of Physics.

## Coverage

| PhySH discipline | Undergraduate | Graduate | Research |
| --- | --- | --- | --- |
| Atomic, Molecular & Optical | Q1, Q2, Q3, Q4 | Q6, Q8 | Q12, Q14 |
| Quantum Information, Science & Technology | Q2, Q5 | Q6, Q7, Q9 | Q10, Q11, Q12, Q13, Q14, Q15 |
| Condensed Matter, Materials & Applied Physics | | Q8 | Q13, Q14 |
| Statistical Physics & Thermodynamics | | Q7 | |
| Particles & Fields | Q3 | | |
| General Physics | Q1 | | Q15 |

Shelf Q is the home of two PhySH disciplines: Atomic, Molecular & Optical and Quantum Information, Science & Technology. The first runs from Q1 to Q4 and on to Q6, Q8 and Q12. The second runs from Q5 to Q15. Lasers and classical optics belong to shelf E (E3, E6), nuclear physics to shelf H, and the condensed matter side of quantum devices to shelf C.

## Concept homes

| Concept | Home volume |
| --- | --- |
| Photoelectric effect, Compton effect | Q1 |
| Blackbody radiation and Planck's law | Q1 |
| Rutherford scattering | Q1 |
| Bohr model and the hydrogen spectrum | Q1 |
| Franck-Hertz experiment | Q1 |
| Stern-Gerlach experiment | Q1 (history), Q2 (theory) |
| De Broglie waves and electron diffraction | Q1 |
| Schrödinger equation, one-dimensional problems, tunnelling | Q2 |
| Quantum harmonic oscillator | Q2 |
| Angular momentum and the hydrogen atom | Q2 |
| Spin one half and the Pauli principle | Q2 |
| Perturbation theory, variational method, WKB | Q2 |
| Fermi's golden rule | Q2 |
| Symmetry, Clebsch-Gordan coefficients, Wigner-Eckart theorem | Q3 |
| Density operator | Q3 |
| Path integral | Q3 |
| Berry phase, Aharonov-Bohm effect | Q3 |
| Scattering theory | Q3 |
| Second quantization | Q3 |
| Quantized electromagnetic field, spontaneous emission | Q3 |
| Dirac equation | Q3 |
| Fine and hyperfine structure, Zeeman and Stark effects | Q4 |
| Lamb shift (measurement) | Q4 |
| Laser cooling and the magneto-optical trap | Q4 |
| Caesium clock and the SI second | Q4 |
| Born-Oppenheimer approximation, molecular spectra | Q4 |
| Qubits, circuits, entanglement | Q5 |
| Bell inequalities and CHSH | Q5 (introduction), Q15 (loophole-free tests) |
| Teleportation, no-cloning | Q5 |
| Grover and Shor algorithms | Q5 |
| Stabilizer codes (first look) | Q5 |
| Coherent and squeezed states, photon statistics | Q6 |
| Hong-Ou-Mandel and Hanbury Brown-Twiss effects | Q6 |
| Jaynes-Cummings model, cavity and circuit QED | Q6 |
| Cavity optomechanics | Q6 |
| Quantum channels and Kraus operators | Q7 |
| Lindblad equation | Q7 |
| Caldeira-Leggett and spin-boson models | Q7 |
| Decoherence | Q7 |
| Quantum trajectories, quantum Zeno effect | Q7 |
| Macroscopic quantum tunnelling (Nobel Prize 2025) | Q7 |
| Bose-Einstein condensation of atoms, Gross-Pitaevskii equation | Q8 |
| Feshbach resonances, BEC-BCS crossover | Q8 |
| Optical lattices, Bose-Hubbard model, superfluid to Mott insulator | Q8 |
| Quantum gas microscope | Q8 |
| Supersolids | Q8 |
| Quantum key distribution and its security | Q9 |
| Quantum repeaters and networks | Q9 |
| Post-quantum cryptography | Q9 |
| Threshold theorem, surface code, decoders | Q10 |
| Quantum LDPC codes, magic states | Q10 |
| BQP, quantum complexity | Q11 |
| Quantum advantage experiments | Q11 |
| Hamiltonian simulation algorithms | Q11 |
| Quantum Fisher information, Heisenberg limit | Q12 |
| Optical clocks and the redefinition of the second | Q12 |
| Thorium-229 nuclear clock | Q12 |
| Atom interferometry | Q12 |
| Transmon and superconducting qubits | Q13 |
| Trapped-ion and neutral-atom hardware | Q13 |
| Majorana qubit claims (hardware side) | Q13 |
| Analogue and digital quantum simulation | Q14 |
| Loophole-free Bell tests | Q15 |
| Kochen-Specker theorem, PBR theorem, Wigner's friend | Q15 |
| Collapse models, gravity-induced entanglement | Q15 |

## Proposed changes

No change to the catalogue was needed.

- **Q1 and R1.** Q1 (year 1) needs relativistic energy and momentum for the photon and the Compton effect, but R1 Special Relativity comes in year 2. No catalogue change is proposed. Q1 chapter 2 teaches the minimum (E² = (pc)² + (mc²)², E = pc for light) and points to R1 as the home of relativity.
- **Q13 and C8.** Q13 chapter 10 treats Majorana qubits, whose physics lives in C8 Mesoscopic Physics and Quantum Transport. C8 is not in the closure of the prerequisites of Q13. No prerequisite is proposed, because the chapter needs only the results; Q13 recalls them and points to C8 as the home.
- **Q10, Q11 and the shared topic of quantum advantage.** Quantum advantage experiments have their home in Q11; Q13 and Q14 cite them. No change to the catalogue.
