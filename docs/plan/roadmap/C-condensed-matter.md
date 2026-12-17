# Shelf C: Condensed matter and materials

Shelf C holds the physics of matter in bulk: crystals and their electrons and phonons, semiconductors, magnets, superconductors, soft matter, glasses and granular media, and the quantum materials that moved fastest from 2010 to 2026. It has 17 volumes in three levels. Two undergraduate volumes in year 4 give the core of a degree: C1 Solid State Physics and C5 Semiconductor Physics and Devices. Seven graduate volumes (C2 to C4 and C6 to C9) give the standard graduate subjects: condensed matter theory, many-body methods, soft matter, magnetism, superconductivity, quantum transport and computational materials science. Eight research volumes (C10 to C17) reach the active fields: topological phases, strongly correlated electrons, moiré materials, spin liquids, tensor network numerics, quantum dynamics out of equilibrium, glasses and jamming, and spintronics with altermagnetism. Each research volume treats its controversies openly: the Majorana claims, the retracted hydride papers, LK-99, the thermal Hall effect in α-RuCl3, and the debate on many-body localization. Shelf Q (Q-quantum.md) is the home of quantum devices as hardware and of cold-atom simulators; this shelf is the home of the materials and the many-body theory behind them.

## Summary

| Code | Title | Level | Year | Prerequisites | Pages | Milestone |
| --- | --- | --- | --- | --- | --- | --- |
| C1 | Solid State Physics | undergraduate | 4 | Q3, T2 | 480 | Band structures that tell metals from insulators |
| C2 | Condensed Matter Physics | graduate | | C1 | 550 | Linear response and the integer quantum Hall effect |
| C3 | Quantum Many-Body Theory | graduate | | C2, F10 | 550 | Fermi liquid theory from diagrams |
| C4 | Soft Matter Physics | graduate | | T2 | 450 | Polymer scaling and liquid crystal order |
| C5 | Semiconductor Physics and Devices | undergraduate | 4 | C1 | 400 | The p-n junction and the Shockley-Queisser limit |
| C6 | Magnetism | graduate | | C2 | 420 | Spin waves and magnetic structures from neutrons |
| C7 | Superconductivity | graduate | | C3 | 450 | BCS theory and the Josephson effect |
| C8 | Mesoscopic Physics and Quantum Transport | graduate | | C2, Q7 | 420 | Conductance quantization and anyon interferometry |
| C9 | Computational Materials Science | graduate | | C2, F11 | 420 | A converged DFT calculation, checked |
| C10 | Topological Phases of Matter | research | | C3 | 460 | The TKNN invariant and topological order |
| C11 | Strongly Correlated Electrons | research | | C6, C7 | 460 | DMFT and the phase diagram of the cuprates |
| C12 | Two-Dimensional and Moiré Materials | research | | C10, C7 | 400 | Flat bands and the FQAH effect |
| C13 | Frustrated Magnets and Quantum Spin Liquids | research | | C6, C10 | 400 | The Kitaev model and its materials |
| C14 | Tensor Networks and Many-Body Numerics | research | | C3, F11, Q5 | 420 | DMRG and the Hubbard model benchmarks |
| C15 | Quantum Dynamics out of Equilibrium | research | | C3, Q7 | 400 | ETH, localization and time crystals |
| C16 | Glasses, Jamming and Granular Matter | research | | C4, T7 | 380 | The jamming transition and swap Monte Carlo |
| C17 | Spintronics and Altermagnetism | research | | C6, C8 | 380 | Spin torques and altermagnetic spin splitting |

Totals: 17 volumes, 7,440 pages. Undergraduate: 2 volumes, 880 pages (year 4: 2 volumes, 880 pages). Graduate: 7 volumes, 3,260 pages. Research: 8 volumes, 3,300 pages.

## Undergraduate

### C1 Solid State Physics

```yaml
code: C1
title: Solid State Physics
slug: solid-state-physics
shelf: C
level: undergraduate
year: 4
prereqs: [Q3, T2]
math3: []
pages: 480
physh: ["Condensed Matter, Materials & Applied Physics"]
status: planned
```

**Why read it.** Why does copper conduct, silicon switch and diamond insulate? This volume answers with the quantum mechanics of electrons in a periodic crystal. You learn to describe crystals and their diffraction, to compute bands and phonons, and to explain the heat capacity and conductivity of real solids from first principles.

**Milestone.** You compute the band structures of graphene and silicon from tight-binding models, explain from them why copper is a metal, silicon a semiconductor and diamond an insulator, and fit the Debye model to measured heat capacities.

**Chapters.** 1 Crystals: Bravais lattices, bases and symmetry; 2 The reciprocal lattice and diffraction: Bragg and Laue conditions, structure factors and powder patterns; 3 Bonding: ionic, covalent, metallic and van der Waals crystals; 4 Lattice vibrations: phonons in one and three dimensions and their dispersion; 5 Thermal properties: the Einstein and Debye models and thermal conductivity; 6 The free electron gas: the Drude and Sommerfeld models, the Fermi surface and the heat capacity of metals; 7 Bloch's theorem: electrons in a periodic potential and the Brillouin zone; 8 Nearly free electrons and band gaps; 9 Tight binding: chains, graphene and silicon; 10 Metals, semiconductors and insulators: filling of bands and holes; 11 Semiclassical dynamics: effective mass, Bloch oscillations and the Hall effect; 12 Magnetism in solids, a first look: dia-, para- and ferromagnetism; 13 Superconductivity, a first look: zero resistance and the Meissner effect.

**Experiments.** Home: the Hall effect with a cheap Hall sensor (such as the SS49E) and a magnet, read by an Arduino; the resistance of a copper wire and of a thermistor against temperature, from ice water to boiling water; the speed of sound in a metal rod from the ring of a tap, recorded and Fourier analysed in phyphox; laser diffraction from a CD and from crossed gratings as a two-dimensional model of crystal diffraction. Historic and open data: X-ray powder patterns of NaCl, Cu and Si computed from structures in the Crystallography Open Database; band structures and densities of states from the Materials Project; low-temperature heat capacity of copper from the NIST cryogenic material properties pages; graphene, first isolated by Novoselov and colleagues (Science 306, 666, 2004).

**Simulations.** `lattice`: generates Bravais lattices and their reciprocal lattices; a · b = 2π δ must hold. `powder`: powder X-ray patterns from structure factors; the peaks of NaCl must match the database pattern. `phonon1d`: the monatomic and diatomic chains; the acoustic branch must have the sound speed at small k. `debye`: Debye and Einstein heat capacities fitted to data; the T³ law must appear at low temperature. `kronig`: the Kronig-Penney model; the gaps must close as the potential vanishes. `tbgraphene`: tight-binding graphene; Dirac cones must appear at K and K′. `tbsilicon`: an sp3 tight-binding model of silicon; the gap must be indirect. `drude`: the Drude AC conductivity and plasma frequency against optical data.

**Sources.** Ashcroft and Mermin, *Solid State Physics* (1976); Kittel, *Introduction to Solid State Physics* (8th edition, 2005); Simon, *The Oxford Solid State Basics* (2013).

**Lean.** Partial support. Physlib has the tight-binding chain with its eigenstates, energies and Brillouin zone (`Physlib/CondensedMatter/TightBindingChain`), and crystals with Bravais lattices and symmetry (`Physlib/CondensedMatter/Crystal`). PhyslibAlpha adds Bloch theory with point symmetry and spectra, the reciprocal lattice, the Brillouin zone and the crystal point groups (`PhyslibAlpha/CondensedMatter/Bloch`, `PhyslibAlpha/CondensedMatter/Crystal`). Mathlib has Fourier series and lattices in ℝⁿ. Band theory in general (`Physlib/CondensedMatter/BandTheory`) is still a placeholder.

**Links.** Math 3.0: math3:A3 Groups, math3:A8 Representations of Finite Groups, math3:N8 Fourier Analysis, math3:C41 Mathematics of Materials. Opens: C2 Condensed Matter Physics, C5 Semiconductor Physics and Devices.

### C5 Semiconductor Physics and Devices

```yaml
code: C5
title: Semiconductor Physics and Devices
slug: semiconductor-physics-and-devices
shelf: C
level: undergraduate
year: 4
prereqs: [C1]
math3: []
pages: 400
physh: ["Condensed Matter, Materials & Applied Physics", "Energy Science & Technology"]
status: planned
```

**Why read it.** Every phone and every solar panel runs on doped silicon. This volume takes you from the band gap to the devices: carriers and doping, the p-n junction, the transistor, the LED, the laser diode and the solar cell. You measure the curves of real devices on your desk and explain them with the physics of C1.

**Milestone.** The ideal diode equation derived from drift and diffusion and checked against your own LED and solar cell curves, and the Shockley-Queisser limit on the efficiency of a single-junction solar cell.

**Chapters.** 1 Semiconductors: band gaps, direct and indirect, and effective masses; 2 Carriers in equilibrium: intrinsic and doped semiconductors and the Fermi level; 3 Transport: drift, diffusion, mobility and the Einstein relation; 4 Generation and recombination: lifetimes and the Haynes-Shockley experiment; 5 The p-n junction: depletion, the diode equation and breakdown; 6 Metal-semiconductor contacts and heterojunctions; 7 The bipolar transistor; 8 The MOS capacitor and the MOSFET; 9 Scaling and the limits of silicon: short channels, FinFETs and gate-all-around; 10 Light and semiconductors: absorption, LEDs and laser diodes; 11 Solar cells and the Shockley-Queisser limit; 12 Low-dimensional semiconductors: quantum wells, two-dimensional electron gases and quantum dots.

**Experiments.** Home: I-V curves of red, green and blue LEDs and of a silicon diode with an Arduino or ESP32; the diode as a thermometer (the forward voltage falls with temperature); the I-V curve and the maximum power point of a small solar cell under a lamp and in sunlight; a photoresistor and a phototransistor against light level measured in phyphox; the Hall effect in a Hall sensor to find the carrier type. Historic and open data: the Shockley-Queisser paper (Journal of Applied Physics 32, 510, 1961); the NREL Best Research-Cell Efficiency chart, as data for the gap between record cells and the limit; band gaps from the Materials Project, with the lesson that DFT gaps are too small.

**Simulations.** `carriers`: carrier densities against temperature and doping; the law of mass action must hold. `driftdiff`: a one-dimensional drift-diffusion solver for a p-n junction; the I-V curve must approach the Shockley equation. `mosfet`: the long-channel MOSFET model; the square law must hold above threshold. `sq`: the Shockley-Queisser limit from the solar spectrum; the maximum must fall near 33 percent at a gap of about 1.3 eV. `qwell`: levels in a finite quantum well; they must match Q2. `ledfit`: fits the measured LED curves to extract the ideality factor.

**Sources.** Sze and Ng, *Physics of Semiconductor Devices* (3rd edition, 2007); Yu and Cardona, *Fundamentals of Semiconductors* (4th edition, 2010); Pierret, *Semiconductor Device Fundamentals* (1996).

**Lean.** Little support. Device physics needs drift-diffusion equations and empirical models that no Lean library states. `Physlib/Units` checks the dimensions of mobilities, diffusion constants and current densities, and Physlib's canonical ensemble gives the Boltzmann factors of carrier statistics.

**Links.** Math 3.0: math3:N4 Ordinary Differential Equations, math3:C1 Numerical Analysis. Opens: B14 The Physics of Computing.

## Graduate

### C2 Condensed Matter Physics

```yaml
code: C2
title: Condensed Matter Physics
slug: condensed-matter-physics
shelf: C
level: graduate
prereqs: [C1]
math3: []
pages: 550
physh: ["Condensed Matter, Materials & Applied Physics"]
status: planned
state: 2026-12
```

**Why read it.** C1 gave you single electrons in perfect crystals. This volume gives you the language of modern condensed matter: broken symmetry, response functions, scattering probes, electrons in strong magnetic fields, disorder and geometric phases in bands. With it you can read current research papers and see how experiments measure the quantities that theory predicts.

**Milestone.** The integer quantum Hall effect: Landau levels, edge states and the Berry curvature formula for the Hall conductance, compared with the von Klitzing data and the exact value h/e² in the 2019 SI.

**Chapters.** 1 Broken symmetry and order parameters: Landau theory and Goldstone modes; 2 Linear response: correlation functions, the fluctuation-dissipation theorem and sum rules; 3 Scattering probes: X-rays, neutrons, electrons and ARPES; 4 Anharmonic phonons: thermal expansion and thermal conductivity; 5 Screening and plasmons: Thomas-Fermi and Lindhard; 6 Electrons in a magnetic field: Landau levels, de Haas-van Alphen oscillations and Fermi surfaces; 7 The integer quantum Hall effect: the experiment and the resistance standard; 8 Berry phase in bands: anomalous velocity and Berry curvature; 9 Electron-phonon coupling: polarons and the Bloch-Grüneisen law; 10 Disorder: Anderson localization, weak localization and scaling theory; 11 Magnetism and superconductivity as broken symmetry, a survey for C6 and C7; 12 Structural transitions and ferroelectrics; 13 Graphene as a case study: Dirac electrons and the half-integer Hall effect.

**Experiments.** Von Klitzing, Dorda and Pepper (Physical Review Letters 45, 494, 1980); the half-integer quantum Hall effect in graphene by Novoselov and colleagues (Nature 438, 197, 2005) and Zhang and colleagues (Nature 438, 201, 2005); phonon dispersion by inelastic neutron scattering; Fermi surfaces from quantum oscillations. Open data: band structures and phonons from the Materials Project; magnetic structures from the Bilbao MAGNDATA database.

**Simulations.** `landau`: Landau levels on a lattice (the Hofstadter butterfly); the Hall conductance of each gap must be an integer. `lindhard`: the Lindhard function in one, two and three dimensions; the static limit must give Thomas-Fermi screening. `anderson`: Anderson localization in one and two dimensions by transfer matrices; the localization length must grow as disorder falls. `weakloc`: the weak localization correction against field. `berrycurv`: Berry curvature of a two-band model on a grid; its integral must be an integer. `landautheory`: Landau free energy for first and second order transitions.

**Recent research.** The 2019 SI fixed h and e, so the von Klitzing constant h/e² is exact. Chang and colleagues (Science 340, 167, 2013) saw the quantum anomalous Hall effect in a magnetic topological insulator. The 2016 Nobel Prize in Physics went to Thouless, Haldane and Kosterlitz for topological phase transitions and topological phases of matter. Huang and colleagues (Nature 546, 270, 2017) found ferromagnetism in a single layer of CrI3. Ortiz and colleagues (Physical Review Letters 125, 247002, 2020) found superconductivity in the kagome metal CsV3Sb5. Tanaka and colleagues (Nature 638, 99, 2025) measured a superfluid stiffness in magic-angle graphene far above the conventional value, a sign of quantum geometry. Open: the role of quantum geometry in transport and superconductivity; a scaling theory of localization with interactions.

**Sources.** Girvin and Yang, *Modern Condensed Matter Physics* (2019); Chaikin and Lubensky, *Principles of Condensed Matter Physics* (1995); Marder, *Condensed Matter Physics* (2nd edition, 2010).

**Lean.** Little support. Physlib has crystals and the tight-binding chain, and placeholder modules for response and band theory (`Physlib/CondensedMatter/Response`, `Physlib/CondensedMatter/BandTheory`). PhyslibAlpha has tight-binding currents. Landau levels can build on the harmonic oscillator of Physlib. The Kubo formula, localization and the Berry curvature formula are not formal; Mathlib has the differential forms and integration needed for Berry curvature only in part.

**Links.** Math 3.0: math3:N12 Spectral Theory, math3:G4 Manifolds, math3:P9 Random Matrices, math3:N47 Random and Quasi-Periodic Schrödinger Operators. Opens: C3 Quantum Many-Body Theory, C6 Magnetism, C8 Mesoscopic Physics and Quantum Transport, C9 Computational Materials Science, E12 Nanophotonics and Metamaterials.

### C3 Quantum Many-Body Theory

```yaml
code: C3
title: Quantum Many-Body Theory
slug: quantum-many-body-theory
shelf: C
level: graduate
prereqs: [C2, F10]
math3: []
pages: 550
physh: ["Condensed Matter, Materials & Applied Physics", "Statistical Physics & Thermodynamics"]
status: planned
state: 2026-12
```

**Why read it.** A solid has 10²³ interacting electrons, and yet simple theories often work. This volume explains why. You learn Green's functions, diagrams and functional integrals, and with them you derive Fermi liquid theory, screening, superfluidity and the instabilities that lead to magnetism and superconductivity. These are the tools of every later research volume on this shelf.

**Milestone.** Landau Fermi liquid theory derived from the diagrammatic expansion, with the quasiparticle residue and lifetime, and the RPA treatment of the electron gas compared with quantum Monte Carlo correlation energies.

**Chapters.** 1 Second quantization and the electron gas; 2 Hartree-Fock theory and its failures; 3 Green's functions at zero temperature: the Lehmann representation and spectral functions; 4 Finite temperature: the Matsubara formalism; 5 Perturbation theory and Feynman diagrams: Wick's theorem and the Dyson equation; 6 The random phase approximation: screening, plasmons and the correlation energy; 7 Landau Fermi liquid theory: quasiparticles and their interactions; 8 Linear response and the Kubo formula; 9 Interacting bosons: Bogoliubov theory and superfluid helium-4; 10 Functional integrals: coherent states and the Hubbard-Stratonovich transformation; 11 The Hubbard model: weak and strong coupling and superexchange; 12 One dimension: Luttinger liquids and bosonization; 13 Instabilities of the Fermi liquid: the Cooper problem and magnetic instabilities.

**Experiments.** The roton spectrum of liquid helium-4 by inelastic neutron scattering by Henshaw and Woods (Physical Review 121, 1266, 1961); Luttinger liquid behaviour in carbon nanotubes by Bockrath and colleagues (Nature 397, 598, 1999); quasiparticle peaks and their widths in ARPES spectra of simple metals.

**Simulations.** `hf`: Hartree-Fock for the electron gas; the exchange energy must match the analytic formula. `rpa`: the RPA correlation energy against the quantum Monte Carlo values of Ceperley and Alder. `matsubara`: Matsubara sums done numerically and by contour; they must agree. `hubbard2`: exact diagonalization of the Hubbard model on small clusters; the strong-coupling limit must give the Heisenberg exchange 4t²/U. `bogoliubov`: the Bogoliubov spectrum for a weakly interacting Bose gas. `bosonize`: free fermions on a ring against the Luttinger liquid predictions.

**Recent research.** LeBlanc and colleagues (Physical Review X 5, 041041, 2015) compared many numerical methods on the two-dimensional Hubbard model. Zheng and colleagues (Science 358, 1155, 2017) found stripe order in the ground state of the doped Hubbard model. Qin and colleagues (Physical Review X 10, 031016, 2020) found no superconductivity in the pure Hubbard model with only nearest-neighbour hopping at the doping they studied. Mazurenko and colleagues (Nature 545, 462, 2017) saw antiferromagnetic order in a cold-atom Hubbard model. Open: the ground state of the doped Hubbard model with next-nearest-neighbour hopping; controlled theories of non-Fermi liquids.

**Sources.** Altland and Simons, *Condensed Matter Field Theory* (2nd edition, 2010); Coleman, *Introduction to Many-Body Physics* (2015); Mahan, *Many-Particle Physics* (3rd edition, 2000); Abrikosov, Gorkov and Dzyaloshinski, *Methods of Quantum Field Theory in Statistical Physics* (1963).

**Lean.** Little support. Physlib has a placeholder for many-body physics (`Physlib/CondensedMatter/ManyBody`) and Fock-space tools only through tensor products of Hilbert spaces. PhyslibAlpha has quasi-local Gibbs states. Green's functions, diagrams and functional integrals are not formal; their rigorous versions need constructive field theory. Finite Hubbard clusters are finite matrices that Mathlib can treat.

**Links.** Math 3.0: math3:N5 Complex Analysis, math3:N7 Functional Analysis, math3:C39 Quantum Many-Body Systems, math3:C19 Statistical Mechanics. Opens: C7 Superconductivity, C10 Topological Phases of Matter, C14 Tensor Networks and Many-Body Numerics, C15 Quantum Dynamics out of Equilibrium.

### C4 Soft Matter Physics

```yaml
code: C4
title: Soft Matter Physics
slug: soft-matter-physics
shelf: C
level: graduate
prereqs: [T2]
math3: []
pages: 450
physh: ["Polymers & Soft Matter"]
status: planned
state: 2026-12
```

**Why read it.** Toothpaste, paint, rubber, soap, liquid crystal screens and living cells are soft: thermal energy is enough to reshape them. This volume shows you how entropy and weak forces build their structure. You learn scaling arguments for polymers, the elasticity of liquid crystals, the physics of colloids and membranes, and the rheology of complex fluids.

**Milestone.** The Flory exponent of a polymer in a good solvent and the de Gennes scaling laws for solutions, checked against your own simulation of self-avoiding walks, and the nematic to isotropic transition in Landau-de Gennes theory.

**Chapters.** 1 Soft matter and the thermal energy scale: forces, entropy and self-assembly; 2 Colloids: Brownian motion (recall T5), DLVO forces and stability; 3 Hard spheres and entropy-driven order: colloidal crystals and glasses; 4 Single polymers: random and self-avoiding walks, the Flory argument; 5 Polymer solutions and melts: blobs, scaling and reptation; 6 Rubber elasticity and gels; 7 Liquid crystals: nematic order, Frank elasticity and defects; 8 Smectic and chiral phases, and liquid crystal displays; 9 Amphiphiles and membranes: micelles, bilayers and the Helfrich energy; 10 Interfaces and wetting: surface tension, capillarity and contact lines; 11 Rheology: viscoelasticity, shear thinning and shear thickening; 12 Soft matter in biology: biomolecular condensates and the cytoskeleton, with active matter left to T10.

**Experiments.** Home: Brownian motion of fat droplets in diluted milk under a phone clip-on microscope, tracked to get the diffusion constant; shear thickening of cornstarch in water; the polarizers of an old LCD screen and the switching of a liquid crystal cell; soap film colours and thinning; the entropic heating of a stretched rubber band, measured with an IR thermometer; viscosity of honey and glycerol by a falling ball timed with phyphox. Historic and modern data: the hard-sphere phase diagram of Pusey and van Megen (Nature 320, 340, 1986); the liquid droplet behaviour of P granules by Brangwynne and colleagues (Science 324, 1729, 2009).

**Simulations.** `saw`: self-avoiding walks by the pivot algorithm; the size exponent must approach 0.588 in three dimensions. `brownian`: Langevin dynamics of colloids; the mean square displacement must grow linearly with the Einstein coefficient. `hardsphere`: Monte Carlo of hard spheres; freezing must occur near volume fraction 0.494. `nematic`: a Lebwohl-Lasher lattice model; the order parameter must jump at the transition. `membrane`: fluctuation spectrum of a Helfrich membrane; it must scale as 1/q⁴. `rheology`: a Maxwell model fitted to oscillatory shear data.

**Recent research.** Marchetti and colleagues (Reviews of Modern Physics 85, 1143, 2013) set out the hydrodynamics of active matter (see T10). He and colleagues (Nature 585, 524, 2020) self-assembled a colloidal diamond lattice. Chen and colleagues (PNAS 117, 2020) characterized the ferroelectric nematic phase of a liquid crystal. Brangwynne and colleagues (2009) opened the study of biomolecular condensates. Open: the physics of condensates in living cells; design rules for self-assembly of photonic crystals; the ferroelectric nematic phase and its applications.

**Sources.** Chaikin and Lubensky, *Principles of Condensed Matter Physics* (1995); Jones, *Soft Condensed Matter* (2002); de Gennes, *Scaling Concepts in Polymer Physics* (1979); Doi, *Soft Matter Physics* (2013).

**Lean.** Little support. Physlib has the canonical ensemble, which gives the Boltzmann weights of the models. Polymer scaling and liquid crystal theory are not formal; the self-avoiding walk exponents are open problems in mathematics except in two dimensions, where they rest on SLE.

**Links.** Math 3.0: math3:P4 Stochastic Processes, math3:N9 Partial Differential Equations, math3:C13 Monte Carlo Methods. Opens: C16 Glasses, Jamming and Granular Matter, T10 Active Matter, B8 Molecular and Cellular Biophysics.

### C6 Magnetism

```yaml
code: C6
title: Magnetism
slug: magnetism
shelf: C
level: graduate
prereqs: [C2]
math3: []
pages: 420
physh: ["Condensed Matter, Materials & Applied Physics"]
status: planned
state: 2026-12
```

**Why read it.** Magnetism is a purely quantum effect: without exchange and spin there would be no fridge magnets and no hard disks. This volume explains where magnetic moments come from, how they order, how they move as spin waves, and how neutrons reveal the order. It ends with chiral magnets, skyrmions and magnets one atom thick.

**Milestone.** Linear spin-wave theory of the Heisenberg ferromagnet and antiferromagnet, and the determination of a magnetic structure from neutron diffraction data, as in the MnO experiment of Shull, Strauser and Wollan (Physical Review 83, 333, 1951).

**Chapters.** 1 Atomic magnetism: Hund's rules, crystal fields and quenching of orbital moments; 2 Exchange: direct exchange, superexchange, double exchange, RKKY and Dzyaloshinskii-Moriya; 3 Mean-field theory: Curie-Weiss, Néel order and susceptibility; 4 The Heisenberg model and spin waves: magnons and the Bloch T^(3/2) law; 5 Neutron scattering: magnetic diffraction and inelastic spectra; 6 Itinerant magnetism: the Stoner criterion; 7 Anisotropy, domains, domain walls and hysteresis; 8 Low dimensions: Mermin-Wagner, the Berezinskii-Kosterlitz-Thouless transition, and two-dimensional magnets; 9 Quantum spin chains: the Bethe ansatz, spinons and the Haldane gap; 10 Chiral magnets and skyrmions; 11 Magnetization dynamics: the Landau-Lifshitz-Gilbert equation and ferromagnetic resonance; 12 Frustration, a first look: the step to C13.

**Experiments.** Home: magnetization and hysteresis of a steel nail in a coil, measured with the magnetometer of a phone in phyphox; the Curie point of nickel shown by a nickel wire that a magnet releases when heated. Historic and modern data: Shull, Strauser and Wollan (1951) for antiferromagnetic MnO; the skyrmion lattice in MnSi by Mühlbauer and colleagues (Science 323, 915, 2009); real-space images of a skyrmion crystal by Yu and colleagues (Nature 465, 901, 2010); ferromagnetism in a monolayer of CrI3 by Huang and colleagues (Nature 546, 270, 2017) and in Cr2Ge2Te6 by Gong and colleagues (Nature 546, 265, 2017). Open data: magnetic structures from the Bilbao MAGNDATA database.

**Simulations.** `meanfield`: Curie-Weiss theory; the susceptibility must diverge at Tc. `ising2d`: Monte Carlo of the 2D Ising model; Tc must agree with Onsager's value. `spinwave`: linear spin waves for ferromagnets and antiferromagnets; the dispersion must be quadratic and linear at small k. `llg`: the Landau-Lifshitz-Gilbert equation for a macrospin; the switching field must match the Stoner-Wohlfarth astroid. `skyrmion`: micromagnetics with the Dzyaloshinskii-Moriya interaction; a skyrmion must form in a window of field. `chain`: exact diagonalization of the spin-1/2 and spin-1 chains; the spin-1 chain must show a gap.

**Recent research.** Mühlbauer and colleagues (2009) and Yu and colleagues (2010) found skyrmion lattices in chiral magnets. Huang and colleagues and Gong and colleagues (Nature, 2017) found magnetic order in van der Waals crystals one or two layers thick. Šmejkal, Sinova and Jungwirth (Physical Review X 12, 031042, 2022) defined altermagnets as a third class of collinear magnets (see C17). Kitaev materials and spin liquid candidates have their home in C13. Open: room-temperature skyrmions for devices; control of two-dimensional magnets by gates.

**Sources.** Blundell, *Magnetism in Condensed Matter* (2001); Coey, *Magnetism and Magnetic Materials* (2010); Auerbach, *Interacting Electrons and Quantum Magnetism* (1994).

**Lean.** Partial support for lattice models. PhyslibAlpha has the Ising model on graphs. Physlib has the two-state canonical ensemble and a placeholder for lattice models. Mathlib has the finite-dimensional linear algebra needed for exact diagonalization of small spin systems. Spin-wave theory, neutron scattering and micromagnetics have little support.

**Links.** Math 3.0: math3:A9 Lie Algebras, math3:P10 Percolation and Lattice Models, math3:C13 Monte Carlo Methods. Opens: C11 Strongly Correlated Electrons, C13 Frustrated Magnets and Quantum Spin Liquids, C17 Spintronics and Altermagnetism.

### C7 Superconductivity

```yaml
code: C7
title: Superconductivity
slug: superconductivity
shelf: C
level: graduate
prereqs: [C3]
math3: []
pages: 450
physh: ["Condensed Matter, Materials & Applied Physics"]
status: planned
state: 2026-12
```

**Why read it.** Superconductors carry current with no loss and expel magnetic fields. This volume explains both, from London and Ginzburg-Landau theory to BCS, and the Josephson effects behind SQUIDs and superconducting qubits. It also teaches you how to tell a real superconductor from a false claim, with the retracted hydride papers and LK-99 as case studies.

**Milestone.** The BCS gap equation solved, with the universal ratio 2Δ/kTc ≈ 3.53, and the Josephson relations derived and used to explain Shapiro steps and the SQUID.

**Chapters.** 1 Phenomena: zero resistance, the Meissner effect and the history from Onnes to Bednorz and Müller; 2 London theory and the penetration depth; 3 Ginzburg-Landau theory: coherence length, type I and type II, and the upper critical field; 4 Vortices and flux quantization: the Abrikosov lattice and pinning; 5 BCS theory: Cooper pairs, the gap equation and the transition temperature; 6 Tunnelling and thermodynamics: measuring the gap; 7 Josephson effects: DC and AC effects, Shapiro steps and SQUIDs; 8 Strong coupling: Eliashberg theory, MgB2 and phonon-mediated records; 9 Unconventional pairing: symmetry classes, d-wave and phase-sensitive tests; 10 High-temperature superconductors: cuprates, iron-based and nickelates, a survey for C11; 11 Hydrides under pressure: H3S and LaH10, and the retractions; 12 How to recognise a superconductor: the four signatures, and LK-99 as a lesson in replication; 13 Superconducting devices: qubits, detectors and magnets.

**Experiments.** Home: levitation of a magnet over a YBCO disk in liquid nitrogen, with a teaching kit and supervision. Historic data: Bednorz and Müller (Zeitschrift für Physik B 64, 189, 1986); superconductivity at 39 K in MgB2 by Nagamatsu and colleagues (Nature 410, 63, 2001); iron-based superconductivity by Kamihara and colleagues (Journal of the American Chemical Society 130, 3296, 2008); d-wave pairing from the SQUID experiment of Wollman and colleagues (Physical Review Letters 71, 2134, 1993) and the tricrystal ring of Tsuei and colleagues (Physical Review Letters 73, 593, 1994); H3S at 203 K under pressure by Drozdov and colleagues (Nature 525, 73, 2015).

**Simulations.** `bcsgap`: the BCS gap equation against temperature; 2Δ(0)/kTc must equal 3.53. `gl1d`: one-dimensional Ginzburg-Landau equations at an interface; the surface energy must change sign at κ = 1/√2. `vortex`: time-dependent Ginzburg-Landau in two dimensions; a vortex lattice must form above Hc1, each vortex carrying one flux quantum. `rcsj`: the resistively and capacitively shunted junction; Shapiro steps must appear at V = nhf/2e. `squid`: the critical current of a DC SQUID against flux; its period must be h/2e. `signatures`: a checklist program that tests a data set for zero resistance, diamagnetic shielding, a heat capacity jump and a field-dependent transition.

**Recent research.** Drozdov and colleagues reported H3S at 203 K (2015) and LaH10 near 250 K (2019) under megabar pressures. Two Nature papers claiming room-temperature superconductivity in hydrides were retracted: Snider and colleagues (Nature 586, 373, 2020) and Dasenbrock-Gammon and colleagues (Nature 615, 244, 2023). In July 2023 Lee, Kim and Kwon claimed room-temperature superconductivity in LK-99 on arXiv; within weeks, groups traced the resistivity drop to Cu2S impurities with a structural transition near 104 °C and the partial levitation to ferromagnetism. Sun and colleagues (Nature 621, 493, 2023) found superconductivity near 80 K in La3Ni2O7 under pressure; Ko and colleagues (Nature 638, 935, 2025) found it in strained thin films at ambient pressure. Cao and colleagues (Nature 556, 43, 2018) found superconductivity in magic-angle graphene (see C12). Open: superconductivity at room temperature and ambient pressure; the pairing mechanism in cuprates and nickelates.

**Sources.** Tinkham, *Introduction to Superconductivity* (2nd edition, 1996); de Gennes, *Superconductivity of Metals and Alloys* (1966); Annett, *Superconductivity, Superfluids and Condensates* (2004).

**Lean.** Little support. The BCS gap equation is a fixed-point problem that Mathlib's analysis can state and solve in a simple form, but neither Physlib nor Mathlib formalizes BCS theory or Ginzburg-Landau theory. The Josephson relations are a pair of ODEs; their phase dynamics can use Mathlib's ODE results. `Physlib/Units` checks the flux quantum h/2e and the Josephson constant 2e/h.

**Links.** Math 3.0: math3:N4 Ordinary Differential Equations, math3:N9 Partial Differential Equations, math3:N7 Functional Analysis. Opens: C11 Strongly Correlated Electrons.

### C8 Mesoscopic Physics and Quantum Transport

```yaml
code: C8
title: Mesoscopic Physics and Quantum Transport
slug: mesoscopic-physics-and-quantum-transport
shelf: C
level: graduate
prereqs: [C2, Q7]
math3: []
pages: 420
physh: ["Condensed Matter, Materials & Applied Physics", "Quantum Information, Science & Technology"]
status: planned
state: 2026-12
```

**Why read it.** When a conductor is smaller than the distance over which electrons keep their phase, Ohm's law fails and quantum mechanics takes over. This volume shows you conductance in units of e²/h, interference in metal rings, single-electron transistors and the noise that reveals fractional charge. It ends with the search for Majorana modes and anyon braiding, two of the most argued topics in the field.

**Milestone.** The Landauer-Büttiker formula and its consequences: conductance quantization in quantum point contacts, the Aharonov-Bohm oscillations of a ring, and the shot noise that measures the charge e/3 of fractional quantum Hall quasiparticles.

**Chapters.** 1 Length scales: Fermi wavelength, mean free path and phase coherence length; 2 The Landauer-Büttiker formalism; 3 Quantum point contacts and conductance quantization; 4 Interference: Aharonov-Bohm rings, weak localization and universal conductance fluctuations; 5 Coulomb blockade and quantum dots; 6 The Kondo effect in quantum dots; 7 Shot noise and counting statistics; 8 Quantum Hall edges: edge channels and electronic interferometers; 9 Fractional charge and anyon statistics: noise, colliders and Fabry-Pérot braiding; 10 Superconducting hybrids: Andreev reflection and the proximity effect; 11 Majorana zero modes in nanowires: the theory, the evidence, the retraction and the topological gap protocol; 12 Quantum transport in graphene and van der Waals devices.

**Experiments.** Conductance quantization by van Wees and colleagues (Physical Review Letters 60, 848, 1988); Aharonov-Bohm oscillations in gold rings by Webb and colleagues (Physical Review Letters 54, 2696, 1985); the Kondo effect in a single-electron transistor by Goldhaber-Gordon and colleagues (Nature 391, 156, 1998); fractional charge from shot noise by de-Picciotto and colleagues (Nature 389, 162, 1997) and Saminadayar and colleagues (Physical Review Letters 79, 2526, 1997); the electronic Mach-Zehnder interferometer of Ji and colleagues (Nature 422, 415, 2003); the anyon collider of Bartolomei and colleagues (Science 368, 173, 2020); anyonic braiding in a Fabry-Pérot interferometer by Nakamura and colleagues (Nature Physics 16, 931, 2020); Majorana signatures by Mourik and colleagues (Science 336, 1003, 2012); the topological gap protocol by Aghaee and colleagues (Physical Review B 107, 245423, 2023).

**Simulations.** `landauer`: transmission through a tight-binding constriction; the conductance must show steps of 2e²/h. `abring`: a ring with flux; the conductance must oscillate with period h/e. `ucf`: conductance fluctuations of disordered samples; their size must approach e²/h. `coulomb`: the single-electron transistor in the orthodox theory; Coulomb diamonds must appear. `shotnoise`: noise of a beam splitter for charge e and e/3; the Fano factor must give the charge. `kitaevwire`: a Kitaev chain and a spin-orbit nanowire with superconductivity; zero modes must appear above the critical field, and the program also shows trivial Andreev states that mimic them.

**Recent research.** Bartolomei and colleagues (Science, 2020) and Nakamura and colleagues (Nature Physics, 2020) gave the first direct evidence of anyonic statistics. Mourik and colleagues (2012) reported zero-bias peaks in nanowires; a 2018 Nature paper on quantized Majorana conductance was retracted in 2021, and later work showed that trivial Andreev states can mimic the signatures. Aghaee and colleagues (2023) proposed the topological gap protocol. Microsoft's Nature paper on interferometric parity measurement (Nature 638, 651, 2025) came with an editors' note that it does not show Majorana zero modes; a Matters Arising by Legg (Nature 654, E22, 2026) questioned the robustness of the gap protocol, and the reply (Nature 654, E27, 2026) acknowledged a code error and kept the parity data. Open: an unambiguous demonstration of Majorana zero modes and of non-Abelian braiding in solid-state devices.

**Sources.** Datta, *Electronic Transport in Mesoscopic Systems* (1995); Nazarov and Blanter, *Quantum Transport* (2009); Ihn, *Semiconductor Nanostructures* (2010); Akkermans and Montambaux, *Mesoscopic Physics of Electrons and Photons* (2007).

**Lean.** Little support. PhyslibAlpha has tight-binding currents and speed limits for transport on chains. The Landauer formula, scattering matrices and noise are not formal. Finite tight-binding models are finite matrices that Mathlib can treat, so the conductance of a small model can be checked.

**Links.** Math 3.0: math3:N12 Spectral Theory, math3:P9 Random Matrices, math3:P4 Stochastic Processes. Opens: C17 Spintronics and Altermagnetism.

### C9 Computational Materials Science

```yaml
code: C9
title: Computational Materials Science
slug: computational-materials-science
shelf: C
level: graduate
prereqs: [C2, F11]
math3: []
pages: 420
physh: ["Condensed Matter, Materials & Applied Physics"]
status: planned
state: 2026-12
```

**Why read it.** Density functional theory predicts the structure and properties of materials from quantum mechanics alone, and machine learning now extends it to millions of compounds. This volume teaches you to run a calculation that you can trust: to converge it, to know where the functional fails, and to judge the claims of high-throughput and AI-driven discovery.

**Milestone.** A converged DFT calculation of the lattice constant, bulk modulus, band structure and phonons of silicon, checked against experiment and against the Δ benchmark of Lejaeghere and colleagues (Science 351, aad3000, 2016).

**Chapters.** 1 The many-electron problem and the Born-Oppenheimer approximation; 2 The Hohenberg-Kohn theorems and the Kohn-Sham equations; 3 Exchange-correlation functionals: LDA, GGA, SCAN and hybrids, and the band gap problem; 4 Plane waves, pseudopotentials and PAW; 5 Brillouin zone sampling, smearing and metals; 6 Structural relaxation and equations of state; 7 Phonons by finite differences and density functional perturbation theory; 8 Beyond DFT: DFT+U, GW and the link to DMFT; 9 Molecular dynamics: ab initio and classical; 10 Machine-learned interatomic potentials; 11 Databases and high-throughput screening; 12 Generative models and autonomous laboratories: promises and critiques; 13 Reproducibility and validation.

**Experiments.** Lejaeghere and colleagues (2016) compared DFT codes on 71 elemental crystals; the open-source codes Quantum ESPRESSO and ABINIT; the databases Materials Project, AFLOW, OQMD, NOMAD and JARVIS; the NIST atomic reference data for electronic structure calculations; the GNoME predictions of Merchant and colleagues (Nature 624, 80, 2023), the A-Lab of Szymanski and colleagues (Nature 624, 86, 2023) and MatterGen by Zeni and colleagues (Nature 639, 624, 2025).

**Simulations.** `atomlda`: a radial Kohn-Sham LDA solver for atoms; total energies must match the NIST atomic reference data. `epm`: an empirical pseudopotential band structure of silicon and germanium; the gaps must be indirect. `pw1d`: a plane-wave Kohn-Sham solver for a one-dimensional crystal; the energy must converge with the cutoff. `md`: velocity Verlet molecular dynamics; total energy must be conserved. `mlpot`: a small neural network potential trained on Lennard-Jones data; the forces must match on test data. `hull`: the convex hull of formation energies from Materials Project data; stable phases must lie on the hull.

**Recent research.** Merchant and colleagues (2023) predicted hundreds of thousands of stable crystals with graph networks; Szymanski and colleagues (2023) reported autonomous synthesis in the A-Lab, and other researchers later questioned whether many of its products were new and correctly identified. Zeni and colleagues (2025) introduced MatterGen, a generative model for inorganic materials. Behler and Parrinello (Physical Review Letters 98, 146401, 2007) introduced neural network potentials; message-passing potentials followed after 2020. Sun, Ruzsinszky and Perdew (Physical Review Letters 115, 036402, 2015) introduced the SCAN meta-GGA functional. Open: reliable band gaps and correlated materials at DFT cost; validation standards for AI-discovered materials.

**Sources.** Martin, *Electronic Structure* (2nd edition, 2020); Giustino, *Materials Modelling Using Density Functional Theory* (2014); Kohanoff, *Electronic Structure Calculations for Solids and Molecules* (2006).

**Lean.** Little support. The Hohenberg-Kohn theorem has a short variational proof that could be formal, but neither Mathlib nor Physlib states it. Mathlib has the linear algebra for eigenvalue problems; the numerics of DFT are outside the scope of Lean. PhyslibAlpha's crystal and Brillouin zone modules support the setup of k-point grids.

**Links.** Math 3.0: math3:C3 Numerical Linear Algebra, math3:C4 Optimization, math3:C12 Mathematics of Machine Learning, math3:C41 Mathematics of Materials. Opens: no physics volume takes C9 as a direct prerequisite; it links to X6 Machine Learning and Physics.

## Research

### C10 Topological Phases of Matter

```yaml
code: C10
title: Topological Phases of Matter
slug: topological-phases-of-matter
shelf: C
level: research
prereqs: [C3]
math3: [math3:G5]
pages: 460
physh: ["Condensed Matter, Materials & Applied Physics"]
status: planned
state: 2026-12
```

**Why read it.** Some properties of matter are fixed by topology and do not change under any small perturbation: the Hall conductance of a quantum Hall state is an integer to parts in a billion. This volume gives you the topological invariants of bands, the topological insulators and semimetals found since 2007, and the topological order of fractional quantum Hall states and spin liquids, with their anyons.

**Milestone.** The TKNN formula that equates the Hall conductance with the Chern number, the Z2 classification of time-reversal-invariant insulators, and the toric code as the simplest topological order with its anyons.

**Chapters.** 1 Berry phase, Berry curvature and the Chern number; 2 The integer quantum Hall effect as topology: the TKNN formula and edge states; 3 The Haldane model and the quantum anomalous Hall effect; 4 The SSH chain and the bulk-boundary correspondence; 5 Time-reversal symmetry and the Z2 invariant: the Kane-Mele and BHZ models; 6 Three-dimensional topological insulators: surface Dirac cones; 7 The tenfold way and symmetry-protected phases; 8 Weyl and Dirac semimetals and Fermi arcs; 9 Crystalline and higher-order topology, and topological quantum chemistry; 10 Topological superconductors and the Kitaev chain; 11 The fractional quantum Hall effect: Laughlin states, composite fermions and anyons; 12 Topological order: the toric code, anyon models and ground-state degeneracy; 13 Non-Abelian anyons and topological quantum computation.

**Experiments.** Tsui, Störmer and Gossard, the fractional quantum Hall effect (Physical Review Letters 48, 1559, 1982); König and colleagues, the quantum spin Hall effect in HgTe wells (Science 318, 766, 2007); Hsieh and colleagues, a three-dimensional topological insulator (Nature 452, 970, 2008); Chang and colleagues, the quantum anomalous Hall effect (Science 340, 167, 2013); Xu and colleagues (Science 349, 613, 2015) and Lv and colleagues (Physical Review X 5, 031013, 2015), the Weyl semimetal TaAs; the toric code state on a superconducting processor by Satzinger and colleagues (Science 374, 1237, 2021); non-Abelian topological order on a trapped-ion processor by Iqbal and colleagues (Nature 626, 505, 2024). Open data: the Topological Materials Database built on topological quantum chemistry.

**Simulations.** `chern`: the Chern number of the Haldane model by the Fukui-Hatsugai-Suzuki method; it must be an integer and change at the gap closings. `ssh`: the SSH chain with open ends; zero-energy edge states must appear in the topological phase. `bhz`: the BHZ model on a ribbon; helical edge states must cross the gap. `wilson`: Wilson loops for a Z2 insulator; the winding must give the invariant. `weyl`: a Weyl semimetal slab; Fermi arcs must connect the projected Weyl points. `kitaevchain`: the Kitaev chain; Majorana end modes must appear for |μ| < 2t. `toric`: the toric code on a torus; the ground-state degeneracy must be 4 and braiding an e around an m must give −1.

**Recent research.** The 2016 Nobel Prize in Physics went to Thouless, Haldane and Kosterlitz. Chang and colleagues (2013) saw the quantum anomalous Hall effect. Xu and colleagues and Lv and colleagues (2015) found Weyl fermions in TaAs. Benalcazar, Bernevig and Hughes (Science 357, 61, 2017) introduced quantized multipole insulators. Bradlyn and colleagues (2017) set out topological quantum chemistry, and three catalogues in Nature 566 (2019) by Vergniory and colleagues, Tang and colleagues, and Zhang and colleagues found topology in a large fraction of known materials. Bartolomei and colleagues and Nakamura and colleagues (2020) saw anyonic statistics. Iqbal and colleagues (2024) and Google Quantum AI and collaborators (Nature 618, 264, 2023) created non-Abelian states on quantum processors. Fractional quantum anomalous Hall states in moiré materials (2023 and 2024) have their home in C12. Open: a classification of interacting topological phases in all dimensions; non-Abelian anyons in a solid; materials with large, robust topological gaps.

**Sources.** Bernevig and Hughes, *Topological Insulators and Topological Superconductors* (2013); Asbóth, Oroszlány and Pályi, *A Short Course on Topological Insulators* (2016); Hasan and Kane, "Topological insulators", Reviews of Modern Physics 82, 3045 (2010); Wen, *Quantum Field Theory of Many-Body Systems* (2004).

**Lean.** Little support, for a clear reason. Mathlib has the fundamental group, homotopy and vector bundles, but not Chern classes or K-theory of bundles over the Brillouin torus, so the TKNN theorem and the tenfold way cannot yet be stated in their natural form. Physlib has a placeholder module for topology in condensed matter (`Physlib/CondensedMatter/Topology`). Finite toric codes are finite-dimensional, so their degeneracy and braiding phases can be checked with Mathlib's linear algebra.

**Links.** Math 3.0: math3:G5 Algebraic Topology, math3:G11 Characteristic Classes, math3:X7 Topological Field Theory, math3:X12 Quantum Topology. Opens: C12 Two-Dimensional and Moiré Materials, C13 Frustrated Magnets and Quantum Spin Liquids, X8 Topology across Physics.

### C11 Strongly Correlated Electrons

```yaml
code: C11
title: Strongly Correlated Electrons
slug: strongly-correlated-electrons
shelf: C
level: research
prereqs: [C6, C7]
math3: []
pages: 460
physh: ["Condensed Matter, Materials & Applied Physics"]
status: planned
state: 2026-12
```

**Why read it.** In some materials the repulsion between electrons is as strong as their kinetic energy, and band theory fails. These materials give high-temperature superconductivity, strange metals and heavy fermions, and they hold the largest open problems of condensed matter. This volume gives you the methods (DMFT, the Kondo problem, quantum criticality) and the materials, from cuprates to the nickelates found from 2019 to 2025.

**Milestone.** The Mott transition in dynamical mean-field theory, and a reading of the cuprate phase diagram (antiferromagnet, pseudogap, d-wave superconductor, strange metal) against the experiments and the numerical results on the Hubbard model.

**Chapters.** 1 Mott insulators: when band theory fails; 2 From Hubbard to t-J: superexchange and doped Mott insulators; 3 The Kondo effect: local moments, the Kondo temperature and the renormalization group; 4 Heavy fermions and the Kondo lattice; 5 Dynamical mean-field theory: the impurity mapping and the Mott transition; 6 Quantum criticality: Hertz-Millis theory and its breakdown; 7 Cuprates: the phase diagram, d-wave pairing and the pseudogap; 8 Charge order and stripes, and quantum oscillations in underdoped cuprates; 9 Iron-based superconductors; 10 Nickelates: infinite-layer films and La3Ni2O7 under pressure and in films; 11 Strange metals and Planckian dissipation; 12 Kagome metals and charge order; 13 What numerics say: the Hubbard model consensus and its limits (with C14).

**Experiments.** Quantum oscillations in underdoped YBa2Cu3O6.5 by Doiron-Leyraud and colleagues (Nature 447, 565, 2007); infinite-layer nickelate superconductivity by Li and colleagues (Nature 572, 624, 2019); La3Ni2O7 near 80 K under pressure by Sun and colleagues (Nature 621, 493, 2023); ambient-pressure superconductivity in strained La3Ni2O7 films by Ko and colleagues (Nature 638, 935, 2025) and in (La,Pr)3Ni2O7 films by Zhou and colleagues (Nature 640, 641, 2025); Planckian scattering in cuprates by Legros and colleagues (Nature Physics 15, 142, 2019); shot noise in a strange metal by Chen and colleagues (Science 382, 907, 2023); the kagome superconductor CsV3Sb5 by Ortiz and colleagues (2020).

**Simulations.** `hubbardatom`: the Hubbard atom; the spectral function must show two peaks split by U. `ipt`: DMFT with the iterated perturbation theory solver on the Bethe lattice; the quasiparticle peak must vanish near the Mott transition. `kondo`: perturbative scaling for the Kondo model; the Kondo temperature must follow exp(−1/(2Jρ)). `tj`: exact diagonalization of the t-J model on small clusters with one and two holes. `planckian`: fits linear-in-T resistivity data to extract the scattering rate in units of kT/ħ. `tcpressure`: a table and plot of Tc against pressure for the nickelate data in the papers above.

**Recent research.** Li and colleagues (2019) found superconductivity in infinite-layer nickelate films. Sun and colleagues (2023) found it near 80 K in La3Ni2O7 above about 14 GPa; Ko and colleagues and Zhou and colleagues (Nature, 2025) found it in compressively strained films at ambient pressure, with onsets above 40 K; Li and colleagues (Nature 649, 871, 2026) reported bulk superconductivity up to 96 K in pressurized La1.57Sm1.43Ni2O7, a samarium-substituted form of La3Ni2O7. Zheng and colleagues (2017) and Qin and colleagues (2020) used many methods to show stripes and the absence of superconductivity in the pure Hubbard model. Legros and colleagues (2019) found a scattering rate near the Planckian bound in cuprates; Chen and colleagues (2023) found suppressed shot noise in a strange metal, which challenges a quasiparticle picture. Open: the mechanism of high-temperature superconductivity; a theory of the strange metal; the pairing symmetry of the nickelates.

**Sources.** Fazekas, *Lecture Notes on Electron Correlation and Magnetism* (1999); Hewson, *The Kondo Problem to Heavy Fermions* (1993); Georges, Kotliar, Krauth and Rozenberg, "Dynamical mean-field theory of strongly correlated fermion systems", Reviews of Modern Physics 68, 13 (1996); Keimer, Kivelson, Norman, Uchida and Zaanen, "From quantum matter to high-temperature superconductivity in copper oxides", Nature 518, 179 (2015).

**Lean.** Little support. The Hubbard model on a finite cluster is a finite matrix, and Mathlib can prove small facts about it (such as the spin symmetry). Physlib has only placeholders for many-body and lattice models. DMFT, the Kondo problem and quantum criticality are not formal; some rigorous results on the Hubbard model (Lieb's theorem on the half-filled ground state) exist on paper and are candidates for formalization.

**Links.** Math 3.0: math3:C39 Quantum Many-Body Systems, math3:N5 Complex Analysis, math3:C3 Numerical Linear Algebra. Opens: X9 Open Problems of Physics in 2026.

### C12 Two-Dimensional and Moiré Materials

```yaml
code: C12
title: Two-Dimensional and Moiré Materials
slug: two-dimensional-and-moire-materials
shelf: C
level: research
prereqs: [C10, C7]
math3: []
pages: 400
physh: ["Condensed Matter, Materials & Applied Physics"]
status: planned
state: 2026-12
```

**Why read it.** Stack two sheets of graphene with a small twist and you get a new material whose electrons can be tuned from insulator to superconductor by a gate. Since 2018, moiré and rhombohedral graphene and twisted semiconductors have produced correlated insulators, superconductivity, and fractional quantum Hall states without a magnetic field. This volume teaches you the models and the experiments of this field.

**Milestone.** The Bistritzer-MacDonald continuum model with its flat bands at the magic angle, and the fractional quantum anomalous Hall effect in twisted MoTe2 and rhombohedral graphene, explained as fractional Chern insulators in Chern bands with favourable quantum geometry.

**Chapters.** 1 Graphene: Dirac electrons, Klein tunnelling and the quantum Hall effect; 2 Van der Waals heterostructures: stacking, hBN encapsulation and gates; 3 Transition metal dichalcogenides: valleys, spin-valley locking and excitons; 4 Moiré superlattices and the continuum model; 5 Magic-angle twisted bilayer graphene: flat bands, correlated insulators and superconductivity; 6 Symmetry breaking and the quantum anomalous Hall effect in moiré graphene; 7 Quantum geometry: the quantum metric, flat-band superfluid stiffness and the 2025 measurements; 8 Fractional Chern insulators in moiré graphene; 9 The fractional quantum anomalous Hall effect in twisted MoTe2; 10 Rhombohedral multilayer graphene: fractional and extended quantum anomalous Hall states and chiral superconductivity; 11 Twisted WSe2 and Hubbard physics in moiré semiconductors; 12 Disorder, twist-angle inhomogeneity and local imaging.

**Experiments.** Cao and colleagues, correlated insulators (Nature 556, 80, 2018) and superconductivity (Nature 556, 43, 2018) in magic-angle graphene; Yankowitz and colleagues (Science 363, 1059, 2019); Sharpe and colleagues (Science 365, 605, 2019); Serlin and colleagues (Science 367, 900, 2020); Xie and colleagues, fractional Chern insulators (Nature 600, 439, 2021); FQAH in twisted MoTe2 by Cai and colleagues (Nature 622, 63, 2023), Zeng and colleagues (Nature 622, 69, 2023), Park and colleagues (Nature 622, 74, 2023) and Xu and colleagues (Physical Review X 13, 031037, 2023); Kang and colleagues, evidence of a fractional quantum spin Hall effect (Nature 628, 522, 2024); Lu and colleagues, FQAH in rhombohedral pentalayer graphene (Nature 626, 759, 2024) and extended QAH states (Nature 637, 1090, 2025); Tanaka and colleagues (Nature 638, 99, 2025) and Banerjee and colleagues (Nature 638, 93, 2025), superfluid stiffness in twisted graphene; Guo and colleagues, superconductivity in twisted WSe2 (Nature 637, 839, 2025).

**Simulations.** `bm`: the Bistritzer-MacDonald model; the Dirac velocity must vanish near 1.1°. `moirelattice`: moiré patterns and their period against twist angle. `chernband`: the Chern number and quantum metric of a flat band; the trace condition must be checked. `stiffness`: the flat-band superfluid weight from the quantum metric, against the conventional estimate. `edfci`: exact diagonalization of a small FCI model on a torus; a threefold degenerate ground state must appear at filling 1/3. `hartreefock`: self-consistent Hartree-Fock for the flat bands at integer fillings.

**Recent research.** Cao and colleagues (2018) opened the field. Sharpe and colleagues (2019) and Serlin and colleagues (2020) found ferromagnetism and a quantized anomalous Hall effect. Xie and colleagues (2021) found fractional Chern insulators in a field. In 2023 four groups observed the fractional quantum anomalous Hall effect at zero field in twisted MoTe2 (Cai, Zeng, Park and Xu and colleagues). Lu and colleagues (2024) observed it in rhombohedral pentalayer graphene aligned with hBN, and in 2025 found extended QAH states. Kang and colleagues (2024) reported evidence of a fractional quantum spin Hall effect. Tanaka and colleagues and Banerjee and colleagues (2025) measured superfluid stiffness that points to quantum geometry. Guo and colleagues (2025) and Xia and colleagues (arXiv 2405.14784, 2024) found superconductivity in twisted WSe2. Han and colleagues (arXiv 2408.15233, 2024) reported signatures of chiral superconductivity in rhombohedral graphene. Open: non-Abelian states at even-denominator fillings without a field; the mechanism of moiré superconductivity; the role of the substrate in rhombohedral graphene.

**Sources.** Andrei and MacDonald, "Graphene bilayers with a twist", Nature Materials 19, 1265 (2020); Bistritzer and MacDonald, "Moiré bands in twisted double-layer graphene", PNAS 108, 12233 (2011); Geim and Grigorieva, "Van der Waals heterostructures", Nature 499, 419 (2013); Katsnelson, *The Physics of Graphene* (2nd edition, 2020).

**Lean.** Little support. Physlib's crystal module and PhyslibAlpha's Bloch theory cover commensurate lattices, but moiré superlattices, continuum models and Chern bands are not formal. Mathlib's linear algebra can check the symmetry of small continuum Hamiltonians truncated to finite matrices.

**Links.** Math 3.0: math3:G5 Algebraic Topology, math3:N12 Spectral Theory, math3:C3 Numerical Linear Algebra. Opens: X7 Quantum Materials for Quantum Technology.

### C13 Frustrated Magnets and Quantum Spin Liquids

```yaml
code: C13
title: Frustrated Magnets and Quantum Spin Liquids
slug: frustrated-magnets-and-quantum-spin-liquids
shelf: C
level: research
prereqs: [C6, C10]
math3: []
pages: 400
physh: ["Condensed Matter, Materials & Applied Physics"]
status: planned
state: 2026-12
```

**Why read it.** When the interactions of a magnet cannot all be satisfied, the spins may never order, even at zero temperature. The result can be a quantum spin liquid, with fractional excitations and emergent gauge fields. This volume gives you the theory, the exactly solvable Kitaev model, and the long search for a material that is certainly a spin liquid, with its debates.

**Milestone.** The exact solution of the Kitaev honeycomb model with Majorana fermions and a Z2 gauge field, and a critical reading of the evidence for a Kitaev spin liquid in α-RuCl3.

**Chapters.** 1 Frustration: triangles, kagome and pyrochlore lattices and ground-state degeneracy; 2 Classical spin liquids: spin ice, Pauling entropy and the Coulomb phase; 3 Emergent magnetic monopoles in spin ice; 4 Order by disorder; 5 Quantum spin liquids: resonating valence bonds and the Lieb-Schultz-Mattis theorem; 6 Gauge theories of spin liquids: Z2 and U(1) liquids, spinons and visons; 7 The Kitaev honeycomb model: the exact solution; 8 Kitaev materials: the Jackeli-Khaliullin mechanism, iridates and α-RuCl3; 9 The thermal Hall debate in α-RuCl3; 10 Kagome and triangular candidates: herbertsmithite, YbMgGaO4 and NaYbSe2; 11 Signatures and their limits: neutron continua, heat capacity, thermal transport and disorder; 12 Synthetic spin liquids on Rydberg arrays and quantum processors.

**Experiments.** Zero-point entropy in spin ice by Ramirez and colleagues (Nature 399, 333, 1999); monopoles and Dirac strings by Morris and colleagues (Science 326, 411, 2009) and the Coulomb phase by Fennell and colleagues (Science 326, 415, 2009); fractionalized excitations in herbertsmithite by Han and colleagues (Nature 492, 406, 2012); the half-integer thermal Hall effect in α-RuCl3 by Kasahara and colleagues (Nature 559, 227, 2018) and Yokoi and colleagues (Science 373, 568, 2021); contrary and alternative results by Czajka and colleagues (Nature Physics 17, 915, 2021; Nature Materials 22, 36, 2023), Bruin and colleagues (Nature Physics 18, 401, 2022) and Lefrançois and colleagues (Physical Review X 12, 021025, 2022); a toric code spin liquid in a Rydberg array by Semeghini and colleagues (Science 374, 1242, 2021).

**Simulations.** `spinice`: Monte Carlo of the nearest-neighbour spin ice model; the residual entropy must approach Pauling's (R/2) ln(3/2). `monopole`: monopole dynamics in a dipolar spin ice. `kitaev`: the Kitaev model in the Majorana representation; the flux-free sector must give the ground state and the gapless spectrum at the isotropic point. `kitaeved`: exact diagonalization of the Kitaev-Heisenberg model on a 24-site cluster; it must agree with the Majorana solution at the Kitaev point. `triangular`: classical Monte Carlo of the triangular antiferromagnet; the 120° order must appear. `thermalhall`: a model of the magnon and phonon thermal Hall response, to show how other carriers can mimic a quantized signal.

**Recent research.** Kasahara and colleagues (2018) reported a half-quantized thermal Hall effect in α-RuCl3; Yokoi and colleagues (2021) supported it with an in-plane field; Czajka and colleagues, Bruin and colleagues and Lefrançois and colleagues (2021 to 2023) reported results that point to bosonic or phonon contributions or do not reproduce the plateau; the debate is not settled and results depend on the sample. Broholm and colleagues (Science 367, eaay0668, 2020) reviewed the field. YbMgGaO4 showed a spinon-like continuum, and later work showed that disorder can mimic it. Semeghini and colleagues and Satzinger and colleagues (2021) made spin liquid states on quantum simulators. Open: a material that all agree is a quantum spin liquid; direct detection of fractional excitations; the ground state of the kagome Heisenberg antiferromagnet.

**Sources.** Lacroix, Mendels and Mila (editors), *Introduction to Frustrated Magnetism* (2011); Savary and Balents, "Quantum spin liquids: a review", Reports on Progress in Physics 80, 016502 (2017); Zhou, Kanoda and Ng, "Quantum spin liquid states", Reviews of Modern Physics 89, 025003 (2017); Kitaev, "Anyons in an exactly solved model and beyond", Annals of Physics 321, 2 (2006).

**Lean.** Little support. PhyslibAlpha has the Ising model on graphs, which covers classical frustration on finite lattices. The exact solution of the Kitaev model on a finite lattice is finite-dimensional linear algebra and is a good formalization target, but it is not yet formal. Spin liquid theory in the thermodynamic limit has no Lean support.

**Links.** Math 3.0: math3:G5 Algebraic Topology, math3:D3 Graph Theory, math3:C13 Monte Carlo Methods. Opens: no physics volume takes C13 as a direct prerequisite; it links to X8 Topology across Physics.

### C14 Tensor Networks and Many-Body Numerics

```yaml
code: C14
title: Tensor Networks and Many-Body Numerics
slug: tensor-networks-and-many-body-numerics
shelf: C
level: research
prereqs: [C3, F11, Q5]
math3: []
pages: 420
physh: ["Condensed Matter, Materials & Applied Physics", "Quantum Information, Science & Technology"]
status: planned
state: 2026-12
```

**Why read it.** The state of 100 spins needs 2¹⁰⁰ numbers, yet ground states of real systems can be stored in far fewer, because their entanglement is limited. This volume teaches you the methods that use this fact (DMRG, matrix product states, PEPS) and the Monte Carlo and neural network methods that compete with them. You learn to judge which method to trust, and how classical numerics answer claims of quantum advantage.

**Milestone.** DMRG for the Heisenberg and Hubbard chains, with the area law and the error control of matrix product states, and the multi-method benchmarks of the two-dimensional Hubbard model.

**Chapters.** 1 Entanglement in ground states: the area law and its proof in one dimension; 2 Matrix product states: canonical forms and the singular value decomposition; 3 DMRG: the algorithm, convergence and practice; 4 Time evolution: TEBD and TDVP; 5 Finite temperature: purification and minimally entangled typical states; 6 PEPS and two-dimensional systems; 7 Tree tensor networks and MERA; 8 Quantum Monte Carlo: world lines and the stochastic series expansion; 9 The sign problem and determinant Monte Carlo; 10 Neural quantum states; 11 Benchmarks: the Hubbard model and frustrated magnets; 12 Tensor networks as simulators of quantum processors.

**Experiments.** The benchmark data of LeBlanc and colleagues (Physical Review X 5, 041041, 2015); Zheng and colleagues (Science 358, 1155, 2017); Qin and colleagues (Physical Review X 10, 031016, 2020); the IBM experiment of Kim and colleagues (Nature 618, 500, 2023) and its tensor network simulation by Tindall and colleagues (PRX Quantum 5, 010308, 2024). Open software: ITensor (Fishman, White and Stoudenmire, SciPost Physics Codebases 4, 2022) and TeNPy.

**Simulations.** `mps`: an MPS library in Go with canonical forms; the norm must be preserved by every gauge move. `dmrg`: two-site DMRG for the Heisenberg chain; the energy per site must approach 1/4 − ln 2. `tebd`: TEBD after a quench in the XXZ chain; entanglement must grow linearly. `sse`: stochastic series expansion for the 2D Heisenberg antiferromagnet; the staggered magnetization must approach the known value. `nqs`: a restricted Boltzmann machine state for small spin chains, after Carleo and Troyer; it must match exact diagonalization. `circuit`: an MPS simulation of a noisy circuit; the fidelity must track the bond dimension.

**Recent research.** White (Physical Review Letters 69, 2863, 1992) introduced DMRG. Landau, Vazirani and Vidick (Nature Physics 11, 566, 2015) gave a polynomial-time algorithm for one-dimensional gapped ground states. Carleo and Troyer (Science 355, 602, 2017) introduced neural network quantum states. Zheng and colleagues (2017) and Qin and colleagues (2020) settled stripe order and the absence of superconductivity in the pure Hubbard model by method consensus. Tindall and colleagues (2024) reproduced the IBM 127-qubit results with belief-propagation tensor networks. Open: controlled methods for two-dimensional fermions at low temperature; the limits of classical simulation of noisy quantum devices.

**Sources.** Schollwöck, "The density-matrix renormalization group in the age of matrix product states", Annals of Physics 326, 96 (2011); Orús, "A practical introduction to tensor networks", Annals of Physics 349, 117 (2014); Cirac, Pérez-García, Schuch and Verstraete, "Matrix product states and projected entangled pair states", Reviews of Modern Physics 93, 045003 (2021); Becca and Sorella, *Quantum Monte Carlo Approaches for Correlated Systems* (2017).

**Lean.** Partial support. Mathlib has the singular value decomposition for matrices in part, tensor products and the spectral theorem in finite dimensions; the QuantumInfo library has von Neumann entropy and entanglement measures. The area law and the convergence of DMRG are not formal.

**Links.** Math 3.0: math3:C3 Numerical Linear Algebra, math3:A17 Matrix Analysis, math3:C13 Monte Carlo Methods, math3:C12 Mathematics of Machine Learning. Opens: X6 Machine Learning and Physics.

### C15 Quantum Dynamics out of Equilibrium

```yaml
code: C15
title: Quantum Dynamics out of Equilibrium
slug: quantum-dynamics-out-of-equilibrium
shelf: C
level: research
prereqs: [C3, Q7]
math3: []
pages: 400
physh: ["Condensed Matter, Materials & Applied Physics", "Statistical Physics & Thermodynamics", "Quantum Information, Science & Technology"]
status: planned
state: 2026-12
```

**Why read it.** An isolated quantum system evolves by a unitary law, yet most systems thermalize. This volume explains how, through the eigenstate thermalization hypothesis, and studies the systems that refuse: integrable models, localized systems, scarred states and time crystals. You also learn the new physics of quantum circuits with measurements, which simulators and processors now test.

**Milestone.** The eigenstate thermalization hypothesis tested numerically on a chaotic spin chain, and the phenomenology of many-body localization with the arguments on both sides of its stability debate.

**Chapters.** 1 Thermalization in isolated systems: the eigenstate thermalization hypothesis; 2 Integrability and generalized Gibbs ensembles; 3 Quenches, light cones and Lieb-Robinson bounds; 4 Many-body localization: local integrals of motion and entanglement growth; 5 The MBL debate: finite-size drift, avalanches and the status of the transition; 6 Floquet systems and prethermalization; 7 Discrete time crystals; 8 Quantum many-body scars and Hilbert space fragmentation; 9 Hydrodynamics and KPZ scaling in spin chains; 10 Operator spreading, out-of-time-order correlators and scrambling; 11 Random circuits and measurement-induced phase transitions; 12 Experiments on simulators and processors.

**Experiments.** Kinoshita, Wenger and Weiss, the quantum Newton's cradle (Nature 440, 900, 2006); Schreiber and colleagues, localization of interacting fermions (Science 349, 842, 2015); Choi and colleagues, localization in two dimensions (Science 352, 1547, 2016); time crystals in ions by Zhang and colleagues (Nature 543, 217, 2017), in NV centres by Choi and colleagues (Nature 543, 221, 2017) and on a superconducting processor by Mi and colleagues (Nature 601, 531, 2022); Bernien and colleagues, scar revivals (Nature 551, 579, 2017); Scheie and colleagues, KPZ scaling in a Heisenberg chain by neutron scattering (Nature Physics 17, 726, 2021); Wei and colleagues, KPZ by quantum gas microscopy (Science 376, 716, 2022); Hoke and colleagues, measurement-induced entanglement on a processor (Nature 622, 481, 2023).

**Simulations.** `eth`: exact diagonalization of a chaotic spin chain; diagonal matrix elements must approach a smooth function of energy, with fluctuations that fall with system size. `levelstats`: level spacing ratios; they must move from Wigner-Dyson to Poisson as disorder grows. `mbl`: entanglement growth after a quench; it must be logarithmic in the localized regime. `floquet`: a kicked spin chain with disorder; the period-doubled response must be robust to pulse errors. `scars`: the PXP model; the revival period must match Bernien and colleagues. `mipt`: random Clifford circuits with measurements; the entanglement must change from volume law to area law at a critical rate.

**Recent research.** Pal and Huse (Physical Review B 82, 174411, 2010) studied the MBL transition. Imbrie (Journal of Statistical Physics 163, 998, 2016) proved MBL in one dimension under an assumption on level attraction. Šuntajs, Bonča, Prosen and Vidmar (Physical Review E 102, 062144, 2020) and Sels and Polkovnikov (Physical Review E 104, 054105, 2021) argued that the transition drifts with system size; De Roeck and Huveneers proposed avalanches that destabilize MBL in higher dimensions, and Morningstar and colleagues (2021) studied avalanches in one dimension. Abanin, Altman, Bloch and Serbyn reviewed the field (Reviews of Modern Physics 91, 021001, 2019). Time crystals appeared in 2017 and on a processor in 2022 (Mi and colleagues). Turner and colleagues (Nature Physics, 2018) explained scars. Li, Chen and Fisher (Physical Review B 98, 205136, 2018) and others introduced measurement-induced transitions; Hoke and colleagues (2023) observed them. Open: whether MBL is a true phase in the thermodynamic limit; the hydrodynamics of integrable spin chains at finite temperature; scalable experiments on measurement-induced transitions without postselection.

**Sources.** D'Alessio, Kafri, Polkovnikov and Rigol, "From quantum chaos and eigenstate thermalization to statistical mechanics and thermodynamics", Advances in Physics 65, 239 (2016); Polkovnikov, Sengupta, Silva and Vengalattore, "Nonequilibrium dynamics of closed interacting quantum systems", Reviews of Modern Physics 83, 863 (2011); Abanin, Altman, Bloch and Serbyn, "Many-body localization, thermalization, and entanglement", Reviews of Modern Physics 91, 021001 (2019); Fisher, Khemani, Nahum and Vijay, "Random quantum circuits", Annual Review of Condensed Matter Physics 14, 335 (2023).

**Lean.** Little support. Lieb-Robinson bounds are a theorem about operator norms that could be formal, and PhyslibAlpha has quasi-local Gibbs states and speed limits for tight-binding chains, which are close. ETH is a hypothesis, not a theorem. Imbrie's proof of MBL is long and has no Lean form.

**Links.** Math 3.0: math3:P9 Random Matrices, math3:P13 Interacting Particles and KPZ Universality, math3:N10 Dynamical Systems, math3:N14 Operator Algebras. Opens: X3 Quantum Information in Gravity and Many-Body Physics.

### C16 Glasses, Jamming and Granular Matter

```yaml
code: C16
title: Glasses, Jamming and Granular Matter
slug: glasses-jamming-and-granular-matter
shelf: C
level: research
prereqs: [C4, T7]
math3: []
pages: 380
physh: ["Polymers & Soft Matter", "Statistical Physics & Thermodynamics"]
status: planned
state: 2026-12
```

**Why read it.** Window glass, sand piles and dense suspensions are solids without crystal order. Why a liquid becomes a glass is one of the oldest open problems in condensed matter. This volume gives you the theories that compete to explain it, the mean-field theory that is exact in infinite dimensions, the jamming transition of grains and foams, and the experiments you can do with sand and rice.

**Milestone.** The jamming transition of soft frictionless spheres, with isostaticity and the scaling of pressure and contact number near the jamming point (O'Hern and colleagues, Physical Review E 68, 011306, 2003), reproduced in your own simulation.

**Chapters.** 1 Supercooled liquids: viscosity, fragility and the Angell plot; 2 Two-step relaxation and mode-coupling theory; 3 Dynamic heterogeneity; 4 Thermodynamics: the Kauzmann paradox, configurational entropy and random first-order transition theory; 5 Mean-field glasses: infinite dimensions and the Gardner transition; 6 Computer glasses: swap Monte Carlo and equilibrium at low temperature; 7 Jamming: the J point, isostaticity and scaling; 8 Low-energy excitations: the boson peak and two-level systems; 9 Mechanics of amorphous solids: plasticity, avalanches and yielding; 10 Granular statics: force chains and the Janssen effect; 11 Granular flows: μ(I) rheology and silo discharge; 12 Spin glasses recalled from T7, and the 2021 Nobel Prize to Parisi.

**Experiments.** Home: the discharge rate of rice or sand from a bottle silo against the orifice width, timed with a phone, to test the Beverloo law; the Janssen effect, with the weight of grains in a tube measured on a kitchen scale; force chains in photoelastic discs (gelatin or polycarbonate) between crossed polarizers; the Brazil nut effect in a shaken jar. Historic and modern data: Weeks and colleagues, direct imaging of dynamic heterogeneity in colloids (Science 287, 627, 2000); Majmudar and Behringer, force chains (Nature 435, 1079, 2005); Berthier and colleagues, swap Monte Carlo and configurational entropy (PNAS 114, 11356, 2017).

**Simulations.** `jamming`: soft-disk packings by energy minimization (FIRE); the excess contact number must scale as the square root of the excess density. `kob`: molecular dynamics of the Kob-Andersen mixture; two-step relaxation must appear on cooling. `swap`: swap Monte Carlo for a polydisperse mixture; it must equilibrate far below the mode-coupling temperature. `beverloo`: discrete element simulation of a silo; the flow rate must scale with the orifice width to the 3/2 power in two dimensions. `forcechain`: the q model of force distributions; the tail must be exponential. `rem`: the random energy model as the simplest glass.

**Recent research.** Charbonneau, Kurchan, Parisi, Urbani and Zamponi (Nature Communications 5, 3725, 2014) found the Gardner transition in the infinite-dimensional theory. Ninarello, Berthier and Coslovich (Physical Review X 7, 021039, 2017) made swap Monte Carlo reach experimental timescales in simulation; Berthier and colleagues (2017) used it to measure configurational entropy. The 2021 Nobel Prize in Physics went to Parisi in part for the theory of disordered systems. Open: whether there is an ideal glass transition; the nature of two-level systems; a predictive theory of yielding.

**Sources.** Berthier and Biroli, "Theoretical perspective on the glass transition and amorphous materials", Reviews of Modern Physics 83, 587 (2011); Parisi, Urbani and Zamponi, *Theory of Simple Glasses* (2020); Liu and Nagel, "The jamming transition and the marginally jammed solid", Annual Review of Condensed Matter Physics 1, 347 (2010); Andreotti, Forterre and Pouliquen, *Granular Media* (2013).

**Lean.** Little support. Rigidity counting (Maxwell's isostatic count) is graph theory that Mathlib can state. Glass theories and granular rheology are not formal; the replica method has no rigorous form in general, though the Parisi formula for the Sherrington-Kirkpatrick model was proved by Talagrand on paper.

**Links.** Math 3.0: math3:P10 Percolation and Lattice Models, math3:C13 Monte Carlo Methods, math3:C4 Optimization, math3:D3 Graph Theory. Opens: no physics volume takes C16 as a direct prerequisite.

### C17 Spintronics and Altermagnetism

```yaml
code: C17
title: Spintronics and Altermagnetism
slug: spintronics-and-altermagnetism
shelf: C
level: research
prereqs: [C6, C8]
math3: []
pages: 380
physh: ["Condensed Matter, Materials & Applied Physics"]
status: planned
state: 2026-12
```

**Why read it.** Electrons carry spin as well as charge, and devices that use spin read every hard disk and store data in MRAM. This volume takes you from giant magnetoresistance to spin-orbit torques and antiferromagnetic memory, and then to altermagnets, a class of magnets proposed in 2022 that split bands by spin without any net magnetization.

**Milestone.** Spin transfer and spin-orbit torques derived and used to explain current-induced switching, and the symmetry classification of collinear magnets into ferromagnets, antiferromagnets and altermagnets, checked against the ARPES evidence for spin splitting in MnTe.

**Chapters.** 1 Spin-dependent transport: the two-current model; 2 Giant magnetoresistance; 3 Tunnelling magnetoresistance and MgO junctions; 4 Spin injection, accumulation and diffusion; 5 Spin transfer torque; 6 The spin Hall effect and spin-orbit torques; 7 Magnetic memory: MRAM and racetrack ideas; 8 Antiferromagnetic spintronics: Néel order switching and terahertz dynamics; 9 Altermagnetism: spin groups and spin splitting without net moment; 10 Altermagnetic materials: MnTe, and the doubts about RuO2; 11 Magnonics and spin caloritronics; 12 Orbitronics: the orbital Hall effect.

**Experiments.** Giant magnetoresistance by Baibich and colleagues (Physical Review Letters 61, 2472, 1988) and Binasch and colleagues (Physical Review B 39, 4828, 1989), for which Fert and Grünberg received the 2007 Nobel Prize in Physics; MgO tunnel junctions by Parkin and colleagues (Nature Materials 3, 862, 2004) and Yuasa and colleagues (Nature Materials 3, 868, 2004); the spin Hall effect by Kato and colleagues (Science 306, 1910, 2004); spin-orbit torque switching by Miron and colleagues (Nature 476, 189, 2011) and Liu and colleagues (Science 336, 555, 2012); electrical switching of the antiferromagnet CuMnAs by Wadley and colleagues (Science 351, 587, 2016); altermagnetic spin splitting in MnTe by Krempaský and colleagues (Nature 626, 517, 2024) and nanoscale imaging of altermagnetic order by Amin and colleagues (Nature 636, 348, 2024); the orbital Hall effect in titanium by Choi and colleagues (Nature 619, 52, 2023).

**Simulations.** `twocurrent`: the two-current model of a spin valve; the GMR ratio must match the Valet-Fert limit for thin layers. `julliere`: the Julliere formula for TMR from spin polarizations. `spindiff`: spin diffusion in a nonlocal spin valve; the signal must decay with the spin diffusion length. `llgs`: the LLG equation with spin transfer and spin-orbit torques; switching must occur above the critical current. `altermagnet`: a minimal two-sublattice tight-binding altermagnet; the bands must split by spin with d-wave symmetry while the net moment stays zero. `spingroup`: classifies collinear magnetic structures from MAGNDATA by their spin group.

**Recent research.** Šmejkal, Sinova and Jungwirth (Physical Review X 12, 031042 and 040501, 2022) set out altermagnetism. Krempaský and colleagues (Nature, 2024) saw the altermagnetic lifting of Kramers degeneracy in MnTe by ARPES; Amin and colleagues (Nature, 2024) imaged and controlled altermagnetic domains in MnTe. RuO2, an early candidate, is now in doubt: muon spin rotation (Hiraishi and colleagues, Physical Review Letters 132, 166702, 2024) and other probes find no magnetic order in bulk crystals. Wadley and colleagues (2016) switched an antiferromagnet electrically. Choi and colleagues (2023) observed the orbital Hall effect. Open: room-temperature altermagnets for devices; efficient readout of antiferromagnetic and altermagnetic states; the size of orbital currents in light metals.

**Sources.** Žutić, Fabian and Das Sarma, "Spintronics: fundamentals and applications", Reviews of Modern Physics 76, 323 (2004); Maekawa, Valenzuela, Saitoh and Kimura (editors), *Spin Current* (2nd edition, 2017); Baltz and colleagues, "Antiferromagnetic spintronics", Reviews of Modern Physics 90, 015005 (2018); Jungwirth, Marti, Wadley and Wunderlich, "Antiferromagnetic spintronics", Nature Nanotechnology 11, 231 (2016).

**Lean.** Little support. Spin groups are groups, and Mathlib's group theory can state the classification of collinear magnetic structures; that is a reasonable formalization target. Physlib's crystal symmetry module covers the crystal part. Transport and torques are not formal.

**Links.** Math 3.0: math3:A3 Groups, math3:N4 Ordinary Differential Equations. Opens: no physics volume takes C17 as a direct prerequisite; it links to X7 Quantum Materials for Quantum Technology.

## Coverage

| PhySH discipline | Undergraduate | Graduate | Research |
| --- | --- | --- | --- |
| Condensed Matter, Materials & Applied Physics | C1, C5 | C2, C3, C6, C7, C8, C9 | C10, C11, C12, C13, C14, C15, C17 |
| Polymers & Soft Matter | | C4 | C16 |
| Statistical Physics & Thermodynamics | | C3 | C15, C16 |
| Quantum Information, Science & Technology | | C8 | C14, C15 |
| Energy Science & Technology | C5 | | |

Shelf C is the home of two PhySH disciplines: Condensed Matter, Materials & Applied Physics, and Polymers & Soft Matter. The first runs through 15 of the 17 volumes. The second has C4 at graduate level and C16 at research level, with active matter in T10 and biological soft matter in B8. Statistical physics in general has its home on shelf T; this shelf uses it in C3, C15 and C16. Energy science appears only through solar cells in C5.

## Concept homes

| Concept | Home volume |
| --- | --- |
| Crystal lattices, reciprocal lattice, X-ray diffraction | C1 |
| Phonons, Einstein and Debye models | C1 |
| Drude and Sommerfeld models | C1 |
| Bloch theorem, bands, Brillouin zone | C1 |
| Tight-binding models, graphene bands | C1 |
| Doping, p-n junction, transistors, LEDs, solar cells | C5 |
| Shockley-Queisser limit | C5 |
| Broken symmetry, Landau theory of order | C2 |
| Linear response, correlation functions, scattering probes | C2 |
| Landau levels, de Haas-van Alphen effect | C2 |
| Integer quantum Hall effect (experiment and standard) | C2 |
| Anderson localization, weak localization | C2 |
| Green's functions, diagrams, Matsubara formalism | C3 |
| RPA, screening, plasmons (many-body theory) | C3 |
| Fermi liquid theory | C3 |
| Kubo formula | C3 |
| Bogoliubov theory, superfluid helium-4 | C3 |
| Hubbard model (theory) | C3 |
| Luttinger liquids, bosonization | C3 |
| Polymers, colloids, liquid crystals, membranes | C4 |
| Rheology | C4 |
| Exchange, Heisenberg model, spin waves | C6 |
| Magnetic neutron diffraction | C6 |
| Skyrmions, two-dimensional magnets | C6 |
| BCS theory, Ginzburg-Landau theory | C7 |
| Josephson effects, SQUIDs | C7 |
| Hydride superconductors and their retractions | C7 |
| LK-99 and the signatures of a superconductor | C7 |
| Landauer-Büttiker formalism, conductance quantization | C8 |
| Coulomb blockade, quantum dots | C8 |
| Shot noise, fractional charge, anyon interferometry | C8 |
| Majorana nanowires and the topological gap protocol | C8 |
| Density functional theory | C9 |
| Materials databases, machine-learned potentials, AI discovery | C9 |
| Berry curvature, Chern number, TKNN formula | C10 |
| Topological insulators, Weyl semimetals | C10 |
| Higher-order topology, topological quantum chemistry | C10 |
| Fractional quantum Hall effect, anyons | C10 |
| Topological order, toric code | C10 |
| Kitaev chain | C10 |
| Mott insulators, Kondo effect, heavy fermions | C11 |
| Dynamical mean-field theory | C11 |
| Cuprates, iron-based superconductors, nickelates | C11 |
| Strange metals, Planckian dissipation | C11 |
| Kagome metals | C11 |
| Twisted bilayer graphene, moiré materials | C12 |
| Fractional Chern insulators, FQAH effect | C12 |
| Rhombohedral graphene | C12 |
| Quantum geometry of flat bands | C12 |
| Spin ice, magnetic monopoles | C13 |
| Quantum spin liquids | C13 |
| Kitaev honeycomb model, Kitaev materials | C13 |
| DMRG, matrix product states, PEPS | C14 |
| Quantum Monte Carlo, sign problem | C14 |
| Neural quantum states | C14 |
| Eigenstate thermalization hypothesis | C15 |
| Many-body localization | C15 |
| Time crystals | C15 |
| Many-body scars | C15 |
| Measurement-induced phase transitions | C15 |
| KPZ scaling in quantum spin chains | C15 |
| Structural glasses, mode-coupling theory | C16 |
| Jamming | C16 |
| Granular matter | C16 |
| GMR, TMR, spin transfer and spin-orbit torques | C17 |
| Antiferromagnetic spintronics | C17 |
| Altermagnetism | C17 |
| Orbitronics | C17 |

## Proposed changes

Applied to the catalogue on 2026-12-17: the prerequisites of C12. The other items need no change.

- **C12 prerequisites.** C12 treats superconductivity in moiré and rhombohedral graphene and in twisted WSe2, but C7 Superconductivity is not in the closure of its prerequisites (C10 needs only C3). Proposal: change C12 from [C10] to [C10, C7]. Neither prerequisite is then redundant. If the catalogue keeps [C10], C12 chapters 5 and 10 recall the needed BCS results and point to C7.
- **C15 and X3.** Measurement-induced phase transitions appear in both C15 and X3 Quantum Information in Gravity and Many-Body Physics. Proposal: C15 is the home of the condensed matter side (random circuits, experiments); X3 points to it and keeps the links to gravity. No catalogue change.
- **C8 and Q13.** The Majorana controversy has its home in C8 (transport physics and the gap protocol); Q13 treats the hardware claims and points to C8. No catalogue change.
