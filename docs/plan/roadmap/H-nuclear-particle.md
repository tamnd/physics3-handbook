# Shelf H: Nuclear, particle and field theory

Shelf H holds the physics of nuclei, elementary particles and quantum fields, from the first cloud chamber on a desk to the research of December 2026 on the Higgs boson, neutrino masses, lattice QCD, conformal field theory and strings. It starts in year 3 with H1 Nuclear and Particle Physics, which reads the particle content of nature from data. Five graduate volumes follow: H2 Quantum Field Theory, H3 Gauge Theories and Renormalization and H4 The Standard Model form the theory core, H5 Nuclear Physics gives the many-body physics of nuclei, and H6 Experimental Particle Physics gives detectors and the analysis of open collider data. Thirteen research volumes end the shelf. Seven are on the Standard Model and its tests: H7 Effective Field Theory, H8 Neutrino Physics, H9 Flavour Physics and CP Violation, H10 QCD, Hadrons and Lattice Field Theory, H11 The Higgs Boson and Collider Physics, H12 Beyond the Standard Model and H19 Precision Tests of the Standard Model. Two are on nuclear matter: H13 Heavy-Ion Collisions and the Quark-Gluon Plasma and H18 Nuclear Structure and Exotic Nuclei. Four are on the structure of quantum field theory: H14 Conformal Field Theory, H15 Scattering Amplitudes, H16 Supersymmetry, Dualities and Generalized Symmetries and H17 String Theory. The shelf takes its quantum mechanics from Q2 and Q3, its relativity from R1 and R3, its electrodynamics from E4, its group theory from F9, its data analysis and computing from F6 and F11, and its statistical field theory from T3 and T4. It feeds shelf A (A10, A13, A16, A18), shelf B (B5, B9), shelf R (R6), F14 and shelf X (X1, X2, X4, X5, X8, X9). The Lean parts tie to Mathlib and to Physlib (formerly PhysLean, and before that HepLean; github.com/leanprover-community/physlib, on Lean v4.36.0). Physlib began as a library for high energy physics, so this shelf has more formal support than most: the Lorentz group and index notation, Wick's theorem, the gauge group and anomaly cancellation of the Standard Model, the CKM and PMNS matrices, the Higgs potential, grand unified and supersymmetric models, and F-theory models.

## Summary

| Code | Title | Level | Year | Pages | Milestone |
| --- | --- | --- | --- | --- | --- |
| H1 | Nuclear and Particle Physics | undergraduate | 3 | 450 | Binding energies, the quark model and three light neutrinos from the Z line shape |
| H2 | Quantum Field Theory | graduate | | 550 | QED cross-sections and the one-loop magnetic moment α/2π |
| H3 | Gauge Theories and Renormalization | graduate | | 550 | Asymptotic freedom and the running of α_s against data |
| H4 | The Standard Model | graduate | | 550 | The electroweak fit and the W mass puzzle |
| H5 | Nuclear Physics | graduate | | 450 | The shell model with configuration mixing against measured spectra |
| H6 | Experimental Particle Physics | graduate | | 420 | The Higgs boson found again in open LHC data |
| H7 | Effective Field Theory | research | | 420 | A global SMEFT fit in the Warsaw basis |
| H8 | Neutrino Physics | research | | 400 | The three-flavour fit and the open questions of mass |
| H9 | Flavour Physics and CP Violation | research | | 400 | The unitarity triangle and CP violation in baryons (2025) |
| H10 | QCD, Hadrons and Lattice Field Theory | research | | 480 | Hadron masses and the muon g-2 vacuum polarization from the lattice |
| H11 | The Higgs Boson and Collider Physics | research | | 420 | The Higgs boson profile of 2026 and the path to its self-coupling |
| H12 | Beyond the Standard Model | research | | 450 | New-physics ideas against the data of 2026 |
| H13 | Heavy-Ion Collisions and the Quark-Gluon Plasma | research | | 380 | The near-perfect fluid: η/s from measured flow |
| H14 | Conformal Field Theory | research | | 450 | 3D Ising exponents from the conformal bootstrap |
| H15 | Scattering Amplitudes | research | | 400 | BCFW, the double copy and the two-body problem of gravity |
| H16 | Supersymmetry, Dualities and Generalized Symmetries | research | | 450 | Seiberg-Witten theory and non-invertible symmetries |
| H17 | String Theory | research | | 500 | Black hole entropy from string microstates, and the swampland |
| H18 | Nuclear Structure and Exotic Nuclei | research | | 380 | The drip lines and the limits of nuclear existence |
| H19 | Precision Tests of the Standard Model | research | | 380 | The final muon g-2 against the 2025 prediction |

Totals: 19 volumes, 8,480 pages. Undergraduate: 1 volume, 450 pages (year 3: 1 volume, 450 pages). Graduate: 5 volumes, 2,520 pages. Research: 13 volumes, 5,510 pages.

## Undergraduate

### H1 Nuclear and Particle Physics

```yaml
code: H1
title: Nuclear and Particle Physics
slug: nuclear-and-particle-physics
shelf: H
level: undergraduate
year: 3
prereqs: [Q2, R1]
math3: []
pages: 450
physh: ["Nuclear Physics", "Particles & Fields"]
status: planned
```

**Why read it.** Everything you can touch is made of up and down quarks, electrons and the forces between them, and this volume shows how physicists found that out. You learn to read a nucleus from its mass, a particle from its decay products and a force from its range, and at the end you can count the light neutrinos from a curve measured at CERN.

**Milestone.** The particle content of the Standard Model read from data: the binding-energy curve and the semi-empirical mass formula fitted to the 2020 atomic mass evaluation, the quark model of hadrons, and the number of light neutrinos (three) from the Z line shape measured at LEP.

**Chapters.** Part I Nuclei. 1 Inside the atom: what did Rutherford's alpha particles hit? Cross-sections and the discovery of the nucleus, recalled from Q1 and made quantitative. 2 Size and shape: how big is a nucleus? Electron scattering, form factors and the law R = r₀A^(1/3). 3 Binding: why is iron-56 near the top of the curve? Mass excess, binding energy and the semi-empirical mass formula. 4 Radioactivity: why does one nucleus decay and its neighbour not? Alpha decay as tunnelling (Gamow), beta decay and the neutrino, gamma decay, decay chains and dating. 5 The nuclear force and the shell model: why are 2, 8, 20, 28, 50, 82 and 126 special? The deuteron, Yukawa's pion and the spin-orbit term. 6 Fission and fusion: where does the energy of reactors and of the Sun come from? Q-values, the fission barrier and the Coulomb barrier of fusion (reactors in B9, stellar burning in A18). Part II Particles. 7 Relativistic kinematics: how do you find a particle that you cannot see? Four-momenta and invariant mass recalled from R1, then thresholds, decay kinematics and the Mandelstam variables. 8 The particle zoo: how many kinds of particle are there? Leptons, hadrons, the four interactions, Feynman diagrams as pictures, and the range of a force from the mass of its carrier. 9 Symmetries and conservation laws: why has no proton been seen to decay? Baryon and lepton number, isospin, strangeness, C, P and T, and the Wu experiment of 1957. 10 Quarks: why do hadrons come in octets and decuplets? SU(3) flavour, the eightfold way, the Ω⁻ of 1964, deep inelastic scattering and colour. 11 The weak interaction: why does it tell left from right? Fermi theory, the W and Z found in 1983, quark mixing and the neutral kaons. 12 Neutrinos: where did the solar neutrinos go? Homestake, Super-Kamiokande (1998), SNO (2001) and two-flavour oscillations. 13 The Standard Model in one picture: why is there a Higgs boson? Electroweak unification in words, the Z line shape and three generations, the discovery of 2012. 14 How detectors see: what does a track in a cloud chamber or in ATLAS mean? Energy loss, tracks, showers and the accelerators that make the beams (in outline; radiation detectors as instruments are in F8, particle detectors in H6, accelerators in E9).

**Experiments.** Home labs: a diffusion cloud chamber made from a plastic box, isopropyl alcohol and dry ice, which shows alpha tracks, cosmic muons and electrons; a Geiger counter kit read by an Arduino, used for counting statistics (Poisson), the inverse-square law and the absorption of beta and gamma rays in aluminium and lead, with potassium chloride salt substitute (potassium-40) as a safe source; the decay of radon daughters collected on a charged balloon, whose count rate falls with a half-life of tens of minutes; a CosmicWatch detector (an open design of a scintillator, a silicon photomultiplier and an Arduino, published by Axani, Frankiewicz and Conrad in 2018) to measure the cosmic muon rate against the zenith angle. Historic data: the scattering data of Geiger and Marsden (1913); the Wu experiment (1957); bubble chamber photographs from CERN; the Z line shape from the LEP experiments ALEPH, DELPHI, L3 and OPAL (Physics Reports 427, 2006). Reference data: the Atomic Mass Evaluation AME2020 (Atomic Mass Data Center), decay data from NuDat at the National Nuclear Data Center, particle properties from the Particle Data Group (PDG), and dimuon events from the CMS data on the CERN Open Data Portal, in which the reader finds the J/ψ, the Υ and the Z.

**Simulations.** `semf`: fits the semi-empirical mass formula to AME2020; check: the coefficients fall in the published ranges, and the residuals peak at the magic numbers. `gamow`: computes alpha-decay half-lives in the WKB approximation; check: the Geiger-Nuttall law, a straight line of log half-life against Z/√Q, for the polonium isotopes. `woodssaxon`: solves for single-particle levels in a Woods-Saxon well with a spin-orbit term; check: the gaps at the magic numbers. `invmass`: computes invariant masses from the four-vectors of CMS open-data dimuon events; check: the J/ψ, Υ and Z peaks sit at the PDG masses. `osc2`: two-flavour oscillation probability; check: the probabilities sum to one, and the first minimum of the survival probability falls at the value of L/E that the formula gives. `zline`: fits a Breit-Wigner with radiative corrections in a simple form to the LEP hadronic cross-section; check: the fitted invisible width gives N_ν close to 3.

**Sources.** Krane, *Introductory Nuclear Physics* (1988); Griffiths, *Introduction to Elementary Particles* (2nd edition, 2008); Martin and Shaw, *Particle Physics* (4th edition, 2017).

**Lean.** Physlib has the Lorentz group and four-vectors (`Physlib/Relativity/LorentzGroup`, `Physlib/Relativity/Special`), the Gell-Mann matrices of SU(3) (`Physlib/Mathematics/Groups/SpecialUnitary/LieAlgebra/GellMann`) and the fermion content of the Standard Model with its charges (`Physlib/Particles/StandardModel`). Lean boxes check the invariance of the invariant mass, the threshold energy of a fixed-target reaction, the charges of the quark model and the conservation laws in a table of decays. Mathlib gives the special unitary groups (`Mathlib/LinearAlgebra/UnitaryGroup`). The units of every displayed equation are checked with `Physlib/Units` (../43-lean.md). The mass formula and the shell model are fits and models, not theorems, and have little support.

**Links.** Uses R1 for four-vectors and Q2 for tunnelling and angular momentum; math3:A3 Groups and math3:A1 Linear Algebra for the quark model. Opens H4 The Standard Model, H5 Nuclear Physics, H6 Experimental Particle Physics, F14 History of Physics since 1945, A16 Compact Objects and High-Energy Astrophysics, B5 Medical Physics and B9 Nuclear Energy and Radiation.

## Graduate

### H2 Quantum Field Theory

```yaml
code: H2
title: Quantum Field Theory
slug: quantum-field-theory
shelf: H
level: graduate
prereqs: [Q3, E4]
math3: [math3:A9, math3:G12]
pages: 550
physh: ["Particles & Fields"]
status: planned
state: 2026-12
```

**Why read it.** Quantum field theory is the language of particle physics, and much of condensed matter and cosmology uses it too. You learn why relativity and quantum mechanics together force particles to be created and destroyed, and you learn to go from a Lagrangian to a cross-section that a detector measures. At the end you compute the first quantum correction to the magnetic moment of the electron, the number that made QED famous.

**Milestone.** The tree-level QED cross-sections for e⁺e⁻ → μ⁺μ⁻ and Compton scattering, computed from the Feynman rules and compared with data, and Schwinger's one-loop anomalous magnetic moment a = α/2π (1948), compared with the measured electron g-2.

**Chapters.** Part I Free fields. 1 Why fields? Why does a relativistic quantum theory need antiparticles and particle creation? Causality and the failure of one-particle wave equations. 2 Spinors: what is a spin-1/2 field? The Lorentz and Poincaré groups and Wigner's classification recalled from F9, their spinor representations, and the Weyl, Dirac and Majorana fields (the Dirac equation as a wave equation is in Q3). 3 The free scalar field: how do particles come out of a field? Canonical quantization, Fock space and the Feynman propagator. 4 The Dirac field: why do electrons obey the exclusion principle? Anticommutators and the spin-statistics connection. 5 The Maxwell field: how do you quantize a field with a gauge freedom? Gauge fixing, photon polarizations and the Gupta-Bleuler method in outline. Part II Interactions. 6 Symmetries: which currents are conserved in a field theory? Noether's theorem for fields (the mechanical version is in M3), C, P and T, and the CPT theorem stated. 7 The S-matrix: what does an experiment measure? The LSZ formula, cross-sections, decay rates and phase space. 8 Perturbation theory: why do Feynman diagrams work? The Dyson series, Wick's theorem and the Feynman rules for φ⁴ and Yukawa theory. 9 QED at tree level: what does the theory predict? Compton scattering (the effect itself is in Q1) and the Klein-Nishina formula, e⁺e⁻ → μ⁺μ⁻, Bhabha scattering, and Rutherford scattering recovered. 10 Path integrals: why is a sum over histories the same theory? Scalar and Grassmann path integrals and generating functionals. Part III Loops. 11 Divergences: why do loops give infinities? Power counting and dimensional regularization. 12 One-loop QED: what does the vacuum do to a charge? Vacuum polarization, the running of α, the electron self-energy and the vertex. 13 The anomalous magnetic moment: why is g not exactly 2? Schwinger's α/2π and the higher orders that meet the measurement. 14 Toward renormalization: why are the predictions finite? Counterterms and renormalizable theories, as a bridge to H3.

**Experiments.** Real data: e⁺e⁻ → μ⁺μ⁻ cross-sections and forward-backward asymmetries from PETRA and LEP, from HEPData and the LEP papers; the running of α measured in small-angle Bhabha scattering at LEP; the Lamb shift (Lamb and Retherford, 1947) as the first loop effect seen (its home is Q4); the electron g-2 of Fan, Myers, Sukra and Gabrielse (2023, Physical Review Letters 130, 071801), measured to 0.13 parts per trillion. A bench experiment, as done in many university laboratories: Compton scattering of the 662 keV gamma ray of caesium-137 in an aluminium rod, measured with a sodium iodide scintillator at several angles and compared with the Klein-Nishina formula. Reference values from PDG and from NIST CODATA.

**Simulations.** `phasespace`: a Monte Carlo phase-space generator for n-body final states; check: the two-body and massless three-body phase-space volumes against their closed forms. `eemumu`: tree-level e⁺e⁻ → μ⁺μ⁻ with event generation; check: σ = 4πα²/3s and the 1 + cos²θ angular distribution. `compton`: the Klein-Nishina cross-section; check: the Thomson limit 8πr_e²/3 at low energy. `wick`: lists the full Wick contractions of products of fields; check: the count (2n − 1)!! for 2n fields, and the symmetry factors of the φ⁴ diagrams to second order. `running`: the one-loop running of α with lepton loops; check: the leptonic shift Δα_lep(M_Z) near 0.0315, the published value. `vertex`: evaluates the one-loop vertex correction with Feynman parameters; check: the magnetic form factor at zero momentum transfer equals α/2π.

**Recent research.** The electron g-2 was measured to 0.13 ppt in 2023 (Fan, Myers, Sukra and Gabrielse) and the QED prediction is known to fifth order in α (Aoyama, Hayakawa, Kinoshita and Nio, 2012). The comparison is now limited by the fine-structure constant: the caesium recoil value (Parker and others, 2018) and the rubidium recoil value (Morel and others, 2020) disagree by more than five standard deviations, an open problem that H19 treats. The mathematical existence of interacting quantum field theories in four dimensions is still open; the Euclidean axioms that a construction must meet are stated in the volume, and the Yang-Mills problem is in H3. In 2024 to 2025 Tooby-Smith formalized index notation (arXiv:2411.07667) and Wick's theorem (arXiv:2505.07939) in Lean, in what is now Physlib. The muon g-2 belongs to H19.

**Sources.** Peskin and Schroeder, *An Introduction to Quantum Field Theory* (1995); Schwartz, *Quantum Field Theory and the Standard Model* (2014); Srednicki, *Quantum Field Theory* (2007); Weinberg, *The Quantum Theory of Fields*, volume I (1995).

**Lean.** Good support for the algebra of free fields. Physlib has the Lorentz group and its Lie algebra (`Physlib/Relativity/LorentzGroup`, `Physlib/Relativity/LorentzAlgebra`), SL(2,C) and the Pauli matrices (`Physlib/Relativity/SL2C`, `Physlib/Relativity/PauliMatrices`), Weyl fermions and bispinors (`Physlib/Relativity/Fermions`, `Physlib/Relativity/Bispinors`), index notation for real and complex Lorentz tensors with contraction and metrics (`Physlib/Relativity/Tensors`), the Klein-Gordon field (`Physlib/ClassicalFieldTheory/KleinGordon`), and the operator algebra of perturbation theory: field specifications, normal and time ordering, Wick contractions and Wick's theorem (`Physlib/QFT/PerturbationTheory`), with first definitions of Feynman diagrams. PhyslibAlpha has a QED Lagrangian with gamma matrices, gauge invariance and mass dimensions (`PhyslibAlpha/Particles/QED`). Mathlib has Clifford algebras (`Mathlib/LinearAlgebra/CliffordAlgebra`). Lean boxes in chapters 2, 4 and 8 state and check the spinor identities, the anticommutation relations and Wick's theorem by reference to Physlib. Loop integrals, dimensional regularization and the path integral have no rigorous definition in any library; they get a written reason.

**Links.** Uses math3:A9 Lie Algebras, math3:G12 Lie Groups and math3:N5 Complex Analysis; math3:C16 Quantum Field Theory gives the rigorous view at research level for a reader who wants proofs. Opens H3 Gauge Theories and Renormalization.

### H3 Gauge Theories and Renormalization

```yaml
code: H3
title: Gauge Theories and Renormalization
slug: gauge-theories-and-renormalization
shelf: H
level: graduate
prereqs: [H2, F9]
math3: [math3:G12, math3:G11]
pages: 550
physh: ["Particles & Fields", "Statistical Physics & Thermodynamics"]
status: planned
state: 2026-12
```

**Why read it.** Three of the four forces are described by gauge theories, and the strong force is a gauge theory whose coupling becomes weak at high energy. You learn how non-abelian gauge fields are quantized, why the constants of nature change with the energy at which you measure them, and why a quantum theory can lose a symmetry that the classical theory has.

**Milestone.** Asymptotic freedom: the one-loop beta function of an SU(N) gauge theory with n_f quark flavours, with coefficient (11N − 2n_f)/3, derived in full (Gross and Wilczek; Politzer; 1973), and the running of α_s compared with the measured values from τ decays to LHC jets.

**Chapters.** Part I Gauge symmetry. 1 Local symmetry: why does a local phase rotation need a photon? Covariant derivatives and minimal coupling; the Aharonov-Bohm effect recalled from Q3. 2 Yang-Mills theory: what changes when the gauge group does not commute? The non-abelian field strength, self-interaction of gluons and Wilson loops. 3 Quantizing gauge fields: why do ghosts appear? The Faddeev-Popov method, gauge fixing and BRST symmetry. 4 Spontaneous symmetry breaking: how can a symmetric law have an asymmetric ground state? Goldstone's theorem, the Higgs mechanism in the abelian model and R_ξ gauges. Part II Renormalization. 5 Renormalizability: which theories make finite predictions with a finite number of inputs? Superficial degree of divergence, counterterms and the BPHZ theorem stated. 6 QED to one loop: what do the Ward-Takahashi identities protect? Charge renormalization and the universality of charge. 7 Wilson's view: why does physics at one scale not depend on the details of another? Integrating out modes, relevant and irrelevant operators, and fixed points (the statistical version is in T4). 8 Running couplings: how do couplings change with energy? The Callan-Symanzik equation, beta functions, anomalous dimensions and leading logarithms. 9 Asymptotic freedom: why are quarks almost free at short distance? The Yang-Mills beta function and the measured running of α_s. Part III Beyond perturbation theory. 10 Anomalies: can a quantum theory lose a classical symmetry? The triangle diagram, π⁰ → γγ and the condition that gauge anomalies cancel. 11 Instantons and the θ vacuum: does the vacuum of a gauge theory have structure? Tunnelling between vacua, the U(1) problem and the strong CP problem (axions in H12). 12 Lattice gauge theory: can a gauge theory be defined without perturbation theory? Wilson's action, the strong-coupling expansion and the area law. 13 Confinement and the mass gap: what is still not proved? The 't Hooft large-N limit, the Polyakov loop, and the Yang-Mills existence and mass gap problem of the Clay Institute (2000).

**Experiments.** Real data: the world average of α_s(M_Z) and its inputs (τ decays, deep inelastic scattering, lattice QCD, event shapes, jets) from the PDG review of QCD; jet cross-sections from ATLAS and CMS on HEPData for α_s at the TeV scale; the R ratio of e⁺e⁻ annihilation to hadrons, from the PDG compilation, as the evidence for three colours; the π⁰ lifetime measured by the PrimEx experiments at Jefferson Lab (published in 2011 and 2020), the test of the axial anomaly; the electron holography experiment of Tonomura and others (1986) on the Aharonov-Bohm effect.

**Simulations.** `alphas`: two-loop running of α_s with flavour thresholds; check: starting from α_s(M_Z) = 0.118, the value at the τ mass agrees with the PDG figure of determinations within its errors. `u1lattice2d`: compact U(1) gauge theory on a two-dimensional lattice; check: the Wilson loops against the exact area law of the two-dimensional theory. `su2lattice`: SU(2) Yang-Mills theory in four dimensions with the heat-bath algorithm; check: the plaquette against the strong-coupling expansion at small β, and Creutz ratios that show a string tension. `pi0`: the decay width of π⁰ → γγ from the anomaly; check: about 7.7 eV, against the PrimEx measurement. `rgflow`: the flow of couplings in a scalar theory with a momentum-shell cutoff; check: the Wilson-Fisher fixed point at order ε.

**Recent research.** Lattice determinations of α_s now rival the best perturbative ones; the step-scaling method of the ALPHA collaboration gave one of the most precise (2017), and the FLAG reviews average the lattice inputs. Since 2015 the language of generalized global symmetries (Gaiotto, Kapustin, Seiberg and Willett) treats confinement as the unbroken one-form centre symmetry; its home is H16. The neutron electric dipole moment measured at PSI (2020), |d_n| < 1.8 × 10⁻²⁶ e cm, keeps the strong CP problem open (H19). The Yang-Mills existence and mass gap problem is open in 2026. Physlib states the Glimm-Jaffe axioms for Euclidean fields, so a reader can see in Lean what a construction would have to prove.

**Sources.** Peskin and Schroeder, *An Introduction to Quantum Field Theory* (1995); Weinberg, *The Quantum Theory of Fields*, volume II (1996); Coleman, *Aspects of Symmetry* (1985); Collins, *Renormalization* (1984).

**Lean.** Physlib has global gauge groups U(1), SU(n) and their products (`Physlib/ClassicalFieldTheory/GaugeTheory`), and PhyslibAlpha has gauge bosons, covariant derivatives, field strengths, gauge transformations and mass dimensions (`PhyslibAlpha/ClassicalFieldTheory/GaugeTheory`). The anomaly conditions of a gauge theory are stated as linear, quadratic and cubic equations on charges (`Physlib/QFT/AnomalyCancellation`), with the solutions for QED with n fermions (`Physlib/QFT/QED/AnomalyCancellation`). The Glimm-Jaffe axioms of Euclidean field theory are in `Physlib/QFT/Euclidean`; lattice field theory begins in `Physlib/LatticeQFT`, with Wilson loops in `PhyslibAlpha/LatticeQFT`. Mathlib's Lie algebras (`Mathlib/Algebra/Lie`) give the Killing form and the structure constants behind the group factors of the beta function. Connections on principal bundles, the BPHZ theorem and the beta function as a computed series have no formal support and get a written reason.

**Links.** Uses math3:G12 Lie Groups and math3:G11 Characteristic Classes; math3:G21 Gauge Theory gives the geometry of connections and instantons at research level. Opens H4 The Standard Model, H14 Conformal Field Theory, H15 Scattering Amplitudes, H16 Supersymmetry, Dualities and Generalized Symmetries, and R6 Quantum Fields in Curved Spacetime.

### H4 The Standard Model

```yaml
code: H4
title: The Standard Model
slug: the-standard-model
shelf: H
level: graduate
prereqs: [H1, H3]
math3: []
pages: 550
physh: ["Particles & Fields"]
status: planned
state: 2026-12
```

**Why read it.** The Standard Model predicts almost every measurement ever made at a particle collider, often to a part in a thousand. You learn its Lagrangian term by term, the measurements that fixed each term, and the loop effects that let LEP predict the top quark and the Higgs boson before they were found. You also learn where it fails, which is where research starts.

**Milestone.** The electroweak fit: from three inputs (α, G_F and M_Z) and the measured masses to the predicted W mass and weak mixing angle, compared with LEP, SLD, Tevatron and LHC data, with the W mass puzzle stated: CDF (2022) 80,433.5 ± 9.4 MeV against ATLAS (2024) 80,366.5 ± 15.9 MeV, CMS 80,360.2 ± 9.9 MeV, and the fit value near 80,353 ± 6 MeV.

**Chapters.** Part I Building the model. 1 The particle content: why these fields and these charges? The gauge group SU(3) × SU(2) × U(1), chiral fermions, hypercharges and anomaly cancellation in each generation. 2 Electroweak symmetry breaking: how do the W and Z get mass while the photon stays massless? The Higgs doublet, the weak mixing angle and the ρ parameter. 3 Fermion masses and mixing: where do masses come from? Yukawa couplings, the CKM matrix, the Jarlskog invariant and the GIM mechanism. 4 QCD in the model: why are hadrons colourless? Colour, the parton model and factorization. Part II Testing it. 5 Neutral currents: how was the Z known before it was seen? Gargamelle (1973), and the W and Z of UA1 and UA2 (1983). 6 The Z pole: what did LEP and SLD measure? The line shape, N_ν = 3, the asymmetries and sin²θ_eff. 7 Radiative corrections: how did LEP predict the top mass? Oblique corrections, the top quark found at the Tevatron (1995), and the indirect limit on the Higgs mass. 8 The W boson: why does its mass matter? W mass measurements from LEP2, the Tevatron and the LHC, and the CDF puzzle. 9 Hadron colliders: how do you compute a cross-section at the LHC? Parton distributions, Drell-Yan, jets and the QCD corrections. 10 The Higgs boson: what was found on 4 July 2012? Production and decay, the discovery channels, spin and parity (the full program is in H11). 11 Flavour: why are flavour-changing neutral currents rare? K and B mixing and the unitarity triangle (the full program is in H9). 12 Neutrino masses: what must be added to the model? Dirac and Majorana masses, the seesaw and the PMNS matrix (the full program is in H8). 13 Accidental symmetries: why is the proton stable in the model? Baryon and lepton number, sphalerons, and the strong CP problem. 14 What the model does not explain: dark matter, the baryon asymmetry, neutrino masses, the hierarchy of scales and gravity, with pointers to H12, X5 and X9.

**Experiments.** Real data: the Z-pole results of ALEPH, DELPHI, L3, OPAL and SLD (Physics Reports 427, 2006); the W mass measurements of CDF (Science, 2022), ATLAS (2024) and CMS (announced 2024); the top mass from the Tevatron and the LHC (PDG); the Higgs discovery papers of ATLAS and CMS (Physics Letters B, 2012). Open data: Z → μμ and W → μν events in the CMS data on the CERN Open Data Portal and in ATLAS Open Data at 13 TeV, used to measure the Z mass and width and the W transverse-mass edge. Historic data: the Gargamelle neutral-current events (1973) and the UA1 and UA2 discovery events (1983). Reference: PDG (Navas and others, Physical Review D 110, 030001, 2024), and the public global electroweak fits of the Gfitter and HEPfit groups.

**Simulations.** `anomalies`: computes the six anomaly conditions for a chiral fermion content; check: the hypercharges of one Standard Model generation satisfy all of them, and the program lists the other rational solutions with the same representations. `ewfit`: the tree-level and leading one-loop electroweak relations; check: the tree-level W mass from (α, G_F, M_Z), and the shift toward the measured value when the top-quark contribution to Δρ is added. `zpole`: fits the Z line shape; check: M_Z, Γ_Z and N_ν against the LEP values. `ckm`: builds the CKM matrix from the Wolfenstein parameters; check: unitarity to rounding error and J near 3 × 10⁻⁵. `drellyan`: leading-order Drell-Yan with a public parton set read from LHAPDF tables; check: the shape of the Z peak in CMS open data, and a total rate within the size of the missing higher orders. `higgsbr`: leading-order Higgs partial widths; check: the branching ratios against the tables of the LHC Higgs Cross Section Working Group within the leading-order accuracy, and a total width of a few MeV.

**Recent research.** The Higgs boson was found by ATLAS and CMS in 2012, and Englert and Higgs received the 2013 Nobel Prize. The W mass is the main open issue of the electroweak fit: CDF (2022) disagrees with the prediction by about seven standard deviations, while ATLAS (2024) and CMS (2024) agree with it. LHC Run 3 ended on 27 June 2026, and the Long Shutdown 3 prepares the High-Luminosity LHC. The anomaly cancellation of the Standard Model, with and without right-handed neutrinos, was among the first results of HepLean, the forerunner of Physlib.

**Sources.** Langacker, *The Standard Model and Beyond* (2nd edition, 2017); Schwartz, *Quantum Field Theory and the Standard Model* (2014); Donoghue, Golowich and Holstein, *Dynamics of the Standard Model* (2nd edition, 2014); Particle Data Group, *Review of Particle Physics* (2024).

**Lean.** The strongest support on the shelf. Physlib has the gauge group of the Standard Model with its possible quotients (`Physlib/Particles/StandardModel/GaugeGroup`), the representations of the fermions (`Physlib/Particles/StandardModel/Representations`, with the fermion fields in `PhyslibAlpha/Particles/StandardModel/Fermions`), the anomaly cancellation conditions and their solution spaces with and without right-handed neutrinos (`Physlib/Particles/StandardModel/AnomalyCancellation`, `Physlib/Particles/BeyondTheStandardModel/RHN/AnomalyCancellation`), the Higgs field and its potential (`Physlib/Particles/StandardModel/HiggsBoson`), the CKM matrix with its invariants, phase freedom and standard parametrization (`Physlib/Particles/FlavorPhysics/CKMMatrix`), and the PMNS matrix (`Physlib/Particles/NeutrinoPhysics`). Lean boxes in chapter 1 state the anomaly conditions as theorems, in chapter 2 the minimum of the Higgs potential, and in chapter 3 the rephasing invariance of the Jarlskog invariant. Radiative corrections, parton distributions and the fit have no formal support.

**Links.** Uses math3:A9 Lie Algebras, math3:G12 Lie Groups and math3:P7 Mathematical Statistics. Opens H7 Effective Field Theory, H8 Neutrino Physics, H10 QCD, Hadrons and Lattice Field Theory, H11 The Higgs Boson and Collider Physics, A10 The Early Universe and A13 Dark Matter.

### H5 Nuclear Physics

```yaml
code: H5
title: Nuclear Physics
slug: nuclear-physics
shelf: H
level: graduate
prereqs: [H1, Q3]
math3: []
pages: 450
physh: ["Nuclear Physics"]
status: planned
state: 2026-12
```

**Why read it.** A nucleus is a quantum many-body system bound by a force that comes from QCD but that nobody can yet derive in full from it. You learn the nucleon-nucleon force, the models that explain nuclear spectra, and the reactions and weak decays that power stars, set the Cabibbo angle and may show that the neutrino is its own antiparticle.

**Milestone.** The nuclear shell model with configuration mixing: the spectra of sd-shell nuclei (oxygen to calcium) computed with the USDB interaction (Brown and Richter, 2006) and compared with the evaluated data of ENSDF, together with the deuteron from a realistic nucleon-nucleon potential.

**Chapters.** 1 The nucleon-nucleon force: what holds the deuteron together? Phase shifts, the tensor force, one-pion exchange and realistic potentials. 2 Few-body nuclei: can the triton be computed exactly? The Faddeev equations and the need for three-nucleon forces. 3 Nuclear matter: why is the density inside every heavy nucleus the same? Saturation, Hartree-Fock and the symmetry energy. 4 The shell model with mixing: how do valence nucleons share their orbits? Residual interactions, configuration mixing and effective interactions. 5 Collective motion: why do some nuclei rotate? Deformation, rotational and vibrational bands, the Bohr-Mottelson model and the interacting boson model. 6 Pairing: why do all even-even nuclei have spin zero in their ground state? BCS theory in nuclei, quasi-spin and odd-even staggering. 7 Electromagnetic transitions: what do gamma rays say about structure? Multipoles, reduced transition rates, Weisskopf units and isomers. 8 Beta decay in nuclei: why is the axial coupling quenched? Fermi and Gamow-Teller transitions, superallowed decays and V_ud. 9 Double beta decay: is the neutrino its own antiparticle? Two-neutrino and neutrinoless modes and their nuclear matrix elements. 10 Reactions: what do you learn by hitting a nucleus? The optical model, compound nucleus, direct reactions and the R-matrix. 11 Fission: why does uranium split into unequal halves? The barrier, shell corrections and fragment yields. 12 Nuclei from first principles: how far does ab initio theory reach? Chiral forces, coupled cluster, the in-medium similarity renormalization group and quantum Monte Carlo (the research front is in H18).

**Experiments.** Real data: nuclear levels and transitions from ENSDF and NuDat (National Nuclear Data Center); masses from AME2020; nucleon-nucleon phase shifts from the Nijmegen partial-wave analysis (NN-OnLine); reaction cross-sections from the EXFOR library of the IAEA; the superallowed 0⁺ → 0⁺ decay survey of Hardy and Towner (2020) for V_ud; double beta decay half-lives and limits from published KamLAND-Zen and GERDA results. A bench experiment: gamma spectroscopy with a sodium iodide or caesium iodide scintillator read by a silicon photomultiplier, on potassium-40 in salt substitute and on a licensed caesium-137 check source, to calibrate energy and measure resolution.

**Simulations.** `deuteron`: solves the radial equations of the deuteron with a realistic potential in coupled S and D waves; check: the binding energy of 2.2246 MeV for which the potential is fitted, and a D-state probability of a few percent. `sdshell`: a configuration-interaction code with the Lanczos method in the sd shell; check: the ground-state energies of oxygen isotopes against the published USDB values. `skyrme`: spherical Skyrme Hartree-Fock; check: the binding energies and charge radii of oxygen-16 and calcium-40 for the SLy4 functional against published values. `pairing`: pairing in a single j shell; check: the exact seniority solution. `ftvalues`: computes ft values with the Fermi function; check: the corrected Ft values of superallowed decays are constant across the published nuclei. `barrier`: a liquid-drop fission barrier with a shell correction for a two-parameter shape; check: the barrier vanishes at fissility x = 1.

**Recent research.** Ab initio theory now reaches heavy nuclei: calculations from chiral forces reached lead-208 and its neutron skin (Hu and others, Nature Physics, 2022). The quenching of g_A in Gamow-Teller decays was explained by two-body currents and correlations (Gysbers and others, Nature Physics, 2019). The neutron skin of lead-208 from PREX-II (2021) and that of calcium-48 from CREX (2022) are hard to fit with the same functional. The Facility for Rare Isotope Beams (FRIB) has operated since 2022. Neutrinoless double beta decay has not been seen; the largest experiments are xenon and germanium detectors, and the nuclear matrix elements differ between methods by a factor of two or more, which the volume treats as an open problem. V_ud from superallowed decays enters the Cabibbo angle anomaly of H19.

**Sources.** Bohr and Mottelson, *Nuclear Structure*, volumes I and II (1969, 1975); Ring and Schuck, *The Nuclear Many-Body Problem* (1980); Bertulani, *Nuclear Physics in a Nutshell* (2007).

**Lean.** Little support. Physlib has no nuclear folder. Mathlib's Lie algebras give sl(2) for the quasi-spin algebra of pairing, so the seniority solution of chapter 6 is a Lean box; the algebra of the liquid-drop barrier and the units of every displayed equation are checked. Angular momentum coupling and the Wigner-Eckart theorem are recalled from Q3; Clebsch-Gordan coefficients are not in Mathlib, so the shell-model formulas get a written reason.

**Links.** Uses math3:N12 Spectral Theory and math3:A9 Lie Algebras. Opens H18 Nuclear Structure and Exotic Nuclei and A18 Nuclear Astrophysics.

### H6 Experimental Particle Physics

```yaml
code: H6
title: Experimental Particle Physics
slug: experimental-particle-physics
shelf: H
level: graduate
prereqs: [H1, F8]
math3: []
pages: 420
physh: ["Particles & Fields", "Nuclear Physics"]
status: planned
state: 2026-12
```

**Why read it.** Every number in the Standard Model was measured by a detector and pulled out of the data by a statistical analysis. You learn how particles lose energy in matter, how trackers, calorimeters and triggers work, and how a collaboration decides that a bump is a particle. You do it with the same open data that ATLAS and CMS released.

**Milestone.** The Higgs boson found again by the reader in the four-lepton channel of the CMS open data, with a profile-likelihood significance computed from the reader's own event selection and compared with the published result for the same data set.

**Chapters.** 1 Particles in matter: how does a charged particle lose energy? The Bethe-Bloch formula, multiple scattering, radiation length and showers. 2 Tracking: how is a track measured to a few micrometres? Ionization in gas and silicon, pixel and strip detectors, and momentum resolution in a magnetic field. 3 Calorimetry: how is the energy of a jet measured? Electromagnetic and hadronic showers, sampling, resolution and compensation. 4 Particle identification: how do you tell a pion from a kaon? Energy loss, time of flight, ring-imaging Cherenkov detectors (the radiation itself is in E5), transition radiation and muon systems. 5 Photodetectors and readout: how does light become a number? Photomultipliers, silicon photomultipliers, front-end electronics and noise. 6 Triggers and data acquisition: how do you keep a thousand events per second out of forty million? Trigger levels, dead time and software triggers. 7 Reconstruction: how do hits become particles? Track fitting with the Kalman filter, vertexing, jets with the anti-kT algorithm, particle flow and missing transverse momentum. 8 Simulation: how do you know what a detector would see? Event generators, Geant4 and data-driven corrections. 9 Statistics for discovery: when is a bump a particle? The profile likelihood, CLs and the look-elsewhere effect recalled from F6, and the 5σ convention of particle physics with its history. 10 Systematic uncertainties: what do you not know? Calibration, nuisance parameters in practice, and unfolding recalled from F6. 11 Rare-event detectors: how do you see a particle that barely interacts? Water Cherenkov detectors, liquid argon time projection chambers, scintillators and low-background methods. 12 Discoveries revisited: how were the W, Z, top quark and Higgs boson found? The discovery papers, redone where open data allow. 13 Detectors for the next decade: what does the High-Luminosity LHC demand? Radiation hardness, timing layers and up to 200 collisions in each bunch crossing.

**Experiments.** Open data: the CERN Open Data Portal (CMS collision data with the Higgs to four-lepton example, and LHCb and ALICE samples), ATLAS Open Data at 13 TeV, and HEPData for the published distributions of almost every LHC paper. Reference data: the PDG review "Passage of particles through matter" and the NIST ESTAR and PSTAR stopping-power tables. Bench experiments: two CosmicWatch detectors in coincidence to measure the cos²θ dependence of the cosmic muon flux; the muon lifetime (about 2.2 μs) from delayed decays in a block of plastic scintillator read by a silicon photomultiplier and a fast microcontroller; the energy loss of alpha particles in air from the range of tracks in a cloud chamber.

**Simulations.** `shower`: an electromagnetic shower Monte Carlo; check: the longitudinal profile and the depth of the shower maximum against the PDG parametrization. `kalman`: Kalman-filter fit of tracks in a solenoid with multiple scattering; check: pull distributions of unit width, and momentum resolution that follows the Gluckstern formula. `antikt`: anti-kT jet clustering; check: the same jets as FastJet on a common set of events. `higgs4l`: the four-lepton analysis of the CMS open data; check: a peak near 125 GeV and a significance near the published value for that data set. `asimov`: discovery significance with the Asimov data set; check: the asymptotic formulas of Cowan, Cranmer, Gross and Vitells (2011) against toy experiments. `muonlife`: fits the decay-time spectrum of the bench experiment; check: the lifetime of negative muons is shorter than 2.197 μs by the amount that capture in carbon predicts.

**Recent research.** LHC Run 3 ended on 27 June 2026, and the ATLAS and CMS upgrades for the High-Luminosity LHC (new all-silicon trackers, the CMS high-granularity endcap calorimeter and timing layers in both experiments) are being installed during Long Shutdown 3. LHCb has read out its full detector at 30 MHz with a software-only trigger since Run 3 began in 2022. Machine learning now runs in triggers and reconstruction; the TrackML challenge (2018) set a benchmark for tracking. CERN adopted an open data policy for the LHC experiments in 2020. Liquid argon time projection chambers have grown from MicroBooNE to the far detectors of DUNE, whose underground installation began in May 2026.

**Sources.** Kolanoski and Wermes, *Particle Detectors: Fundamentals and Applications* (2020); Grupen and Shwartz, *Particle Detectors* (2nd edition, 2008); Leo, *Techniques for Nuclear and Particle Physics Experiments* (2nd edition, 1994); Cowan, *Statistical Data Analysis* (1998).

**Lean.** Little support, because detector physics is empirical. Lean boxes check the Kalman update as linear algebra with Mathlib matrices, the Neyman-Pearson lemma as a statement in Mathlib's measure theory, and the units of the Bethe-Bloch formula with `Physlib/Units`. Wilks's theorem and the asymptotic formulas are stated with a written reason.

**Links.** Uses math3:P7 Mathematical Statistics and math3:C13 Monte Carlo Methods. Opens H11 The Higgs Boson and Collider Physics.

## Research

### H7 Effective Field Theory

```yaml
code: H7
title: Effective Field Theory
slug: effective-field-theory
shelf: H
level: research
prereqs: [H4]
math3: []
pages: 420
physh: ["Particles & Fields", "Nuclear Physics"]
status: planned
state: 2026-12
```

**Why read it.** Physics at one energy scale does not need the full details of physics at a much higher scale, and effective field theory turns that fact into a method with error bars. You learn to build the most general theory that fits the known symmetries and fields, to count powers of a small ratio, and to read the size of new physics from deviations in precise data. Most of particle and nuclear phenomenology in 2026 is done in this language.

**Milestone.** A global fit of the Standard Model Effective Field Theory (SMEFT) at dimension six in the Warsaw basis (Grzadkowski, Iskrzynski, Misiak and Rosiek, 2010) to electroweak precision, Higgs, diboson and top-quark data, with the bounds on each Wilson coefficient turned into a lower bound on the scale of new physics.

**Chapters.** 1 Decoupling: why can you compute chemistry without knowing about the top quark? Scales, the Appelquist-Carazzone theorem (1975) and the logic of an effective theory. 2 Matching and running: how is the Fermi theory derived from the W boson? Tree and loop matching, the operator product expansion and leading logarithms. 3 Power counting: how big is an operator that you cannot compute? Naive dimensional analysis and the expansion parameter. 4 Chiral perturbation theory: what do pions know about QCD? The chiral Lagrangian (Weinberg, 1979; Gasser and Leutwyler, 1984), low-energy constants and pion scattering lengths. 5 Heavy quarks: why do B and D mesons share a spectrum? Heavy quark effective theory and the Isgur-Wise function. 6 Non-relativistic QCD: how are quarkonium and toponium described? NRQCD, potential NRQCD and the top-quark pair threshold. 7 Soft-collinear effective theory: why do jets have logarithms? Factorization and resummation. 8 Nuclear effective theories: can nuclear forces be derived with error bars? Pionless and chiral EFT (Weinberg, 1990 and 1991) and their power counting debate. 9 The SMEFT: what is the most general extension of the Standard Model above the weak scale? The Weinberg operator at dimension five and the Warsaw basis at dimension six, with 2499 independent baryon-number-conserving real parameters for three generations. 10 Running and mixing of SMEFT operators: how do coefficients at 10 TeV show up at 100 GeV? The one-loop anomalous dimensions (Alonso, Jenkins, Manohar and Trott, 2013 and 2014) and the low-energy effective theory below the W mass. 11 Global fits: what do the data say? Fit inputs, correlations, truncation of the expansion and flat directions. 12 Positivity and HEFT: which coefficients are allowed by causality and unitarity? Positivity bounds (Adams and others, 2006) and the Higgs effective field theory.

**Experiments.** Real data: Z-pole and W-mass data (Physics Reports 427, 2006, and later W mass results); Higgs signal strengths and simplified template cross-sections from ATLAS and CMS on HEPData; diboson and top-quark differential distributions from HEPData; pion-pion scattering lengths from the NA48/2 kaon decay data (2010); the neutron-proton phase shifts of the Nijmegen analysis. The top-quark pair threshold: CMS (March 2025, arXiv:2503.22382) and ATLAS (July 2025, ATLAS-CONF-2025-008) found an excess of top-quark pairs near threshold, consistent with a quasi-bound toponium state; CMS measured 8.8 ± 1.3 pb, and ATLAS measured 9.0 ± 1.3 pb with a significance of 7.7 standard deviations. Published global fit codes for comparison: SMEFiT, fitmaker and HEPfit.

**Simulations.** `fermi`: tree-level matching of W exchange to a four-fermion operator; check: G_F/√2 = g²/(8M_W²), and the muon lifetime from G_F. `pipi`: chiral perturbation theory for pion-pion scattering; check: the leading-order isospin-zero S-wave scattering length 0.16 (Weinberg, 1966), and a shift toward the measured value near 0.22 at higher orders. `quarkonium`: the Schrödinger equation with the Cornell potential; check: charmonium and bottomonium levels within about 50 MeV of the PDG values for the fitted parameters. `toponium`: the Green function of the top-quark pair near threshold with a Coulomb potential and the top width; check: the 1S binding energy agrees with the Coulomb formula (C_F α_s)² m_t/4 in the narrow-width limit. `smeftfit`: a linear fit of a few SMEFT coefficients to electroweak precision data; check: with all coefficients zero the fit reproduces the Standard Model χ², and single-coefficient bounds have the published order of magnitude. `posit`: forward dispersion relation for a scattering amplitude; check: the coefficient of s² is positive for every unitary model in a test set.

**Recent research.** The SMEFT program grew from the Warsaw basis (2010) to global fits of LHC, LEP and flavour data by several groups (SMEFiT, fitmaker, HEPfit) with dozens of coefficients at once. The counting of operators by Hilbert series (Henning, Lu, Melia and Murayama, 2017) gave a systematic way to build bases at any dimension. Positivity bounds became a program of their own after 2019, with the EFT-hedron and bootstrap bounds on Wilson coefficients (H14, H15). In 2025 CMS and ATLAS saw an excess at the top-quark pair threshold that NRQCD explains as a quasi-bound toponium state; how much of it is toponium, and how to model it in event generators, is open in 2026. In nuclear physics the power counting of chiral EFT is still disputed, and uncertainty quantification of nuclear forces with Bayesian methods is active (H18).

**Sources.** Burgess, *Introduction to Effective Field Theory* (2020); Manohar and Wise, *Heavy Quark Physics* (2000); Brivio and Trott, *The Standard Model as an Effective Field Theory* (Physics Reports, 2019).

**Lean.** Partial support. PhyslibAlpha assigns mass dimensions to fields and operators (`PhyslibAlpha/Particles/QED/MassDimension`, `PhyslibAlpha/ClassicalFieldTheory/GaugeTheory/GaugeBoson/LocalGaugeFieldAlgebra/MassDim`), so a Lean box checks that each operator in the Warsaw basis has mass dimension six and is a gauge singlet under the representations of `Physlib/Particles/StandardModel`. The units of each matching relation are checked with `Physlib/Units`. Matching at loop level, the operator product expansion and renormalization group equations have no formal support and get a written reason.

**Links.** Uses math3:N23 Special Functions, Asymptotics and Approximation and math3:P7 Mathematical Statistics. Opens H9 Flavour Physics and CP Violation and H12 Beyond the Standard Model.

### H8 Neutrino Physics

```yaml
code: H8
title: Neutrino Physics
slug: neutrino-physics
shelf: H
level: research
prereqs: [H4]
math3: []
pages: 400
physh: ["Particles & Fields", "Nuclear Physics"]
status: planned
state: 2026-12
```

**Why read it.** Neutrino masses are the first sure sign of physics beyond the Standard Model, and nobody yet knows their size, their order, or whether a neutrino is its own antiparticle. You learn the theory of oscillations in vacuum and in matter, how detectors from a mine in South Dakota to the JUNO sphere in China measured them, and which experiments of the next ten years will answer the open questions.

**Milestone.** The three-flavour global fit: the two mass splittings and three mixing angles from solar, atmospheric, reactor and accelerator data, with the open questions stated as numbers: the mass ordering, the CP phase, the octant of θ23, the absolute mass scale and the Dirac or Majorana nature.

**Chapters.** 1 The invisible particle: how was a particle that barely interacts found? Pauli (1930), Fermi theory and the reactor experiment of Cowan and Reines (1956). 2 Oscillations in vacuum: why does a neutrino change flavour? Mixing, the PMNS matrix, and the two- and three-flavour formulas. 3 Oscillations in matter: why does the Sun change neutrinos? The MSW effect, adiabatic conversion and the solar density profile. 4 Solar neutrinos: how was the solar neutrino problem solved? The problem as astrophysics is in A2; this chapter gives the particle physics solution: Homestake, the gallium experiments, Super-Kamiokande, SNO (2001) and the Borexino measurement of CNO neutrinos (2020). 5 Atmospheric and accelerator neutrinos: how was the mass splitting Δm²31 found? Super-Kamiokande (1998), K2K, MINOS, T2K and NOvA. 6 Reactor neutrinos: what did θ13 change? KamLAND, Daya Bay (2012) and JUNO. 7 The global fit: what is known and how well? The fit of all data and its tensions. 8 The absolute mass: how heavy is a neutrino? Tritium beta decay to KATRIN, and the bounds from cosmology (A8, A11). 9 Majorana or Dirac: is lepton number conserved? Neutrinoless double beta decay, the effective Majorana mass and the nuclear matrix elements of H5. 10 Interactions: how do neutrinos scatter off nuclei? Cross-sections at accelerator energies, nuclear effects and coherent elastic scattering (COHERENT, 2017). 11 Anomalies and sterile neutrinos: is there a fourth neutrino? LSND, MiniBooNE, the gallium and reactor anomalies, and MicroBooNE. 12 The next decade: what will settle the open questions? DUNE, Hyper-Kamiokande, JUNO, the next double beta decay experiments, and neutrinos from the sky (X4).

**Experiments.** Real data: the published spectra and fits of Super-Kamiokande, SNO, Borexino, KamLAND, Daya Bay, T2K and NOvA; the joint T2K and NOvA analysis (Nature 646, 818, October 2025), which found no preference for either mass ordering; the first JUNO results (November 2025, 59.1 days of data): sin²θ12 = 0.3092 ± 0.0087 and Δm²21 = (7.50 ± 0.12) × 10⁻⁵ eV²; KATRIN, m_ν < 0.45 eV at 90% confidence (Science 388, 180, 2025); the MicroBooNE result (Nature 648, 64, December 2025), which excludes at 95% confidence the explanation of the low-energy excess by a single light sterile neutrino; COHERENT (Science, 2017). Global fit tables from the NuFIT group. Historic data: the Homestake chlorine counts (Cleveland and others, 1998).

**Simulations.** `osc3`: three-flavour oscillation probabilities in vacuum and in matter of constant density; check: the probabilities of each row sum to one, and the MSW resonance falls at the density that the two-flavour formula predicts. `solarmsw`: adiabatic conversion of solar neutrinos with the standard solar model density; check: a survival probability near 0.55 at pp energies and near 0.3 for boron-8 energies, as Borexino and SNO found. `reactor`: the reactor antineutrino spectrum at a baseline of 52.5 km with energy resolution; check: a fit to an Asimov data set returns the input parameters, and the fast oscillation from Δm²31 is visible at 3% resolution. `tritium`: the tritium beta spectrum near its endpoint; check: the shape difference between m_ν = 0 and m_ν = 1 eV, and the fraction of decays in the last electronvolt, near 2 × 10⁻¹³. `seesaw`: diagonalizes a type-I seesaw mass matrix; check: light masses m_D²/M to leading order, and a unitary mixing matrix. `mbb`: the effective Majorana mass against the lightest neutrino mass for both orderings; check: the inverted-ordering band does not go below about 0.015 eV for the global-fit parameters.

**Recent research.** Daya Bay measured θ13 in 2012, which opened the search for leptonic CP violation; Kajita and McDonald received the 2015 Nobel Prize for oscillations. KATRIN set m_ν < 0.45 eV in 2025. JUNO started on 26 August 2025 and published its first solar-parameter measurements in November 2025; its main aim is the mass ordering. The joint T2K and NOvA analysis (2025) does not prefer either ordering. MicroBooNE (2025) excludes the single-sterile-neutrino explanation of the MiniBooNE excess at 95% confidence. Cosmological bounds on the sum of neutrino masses from the CMB and from DESI now press on the lower limit of about 0.06 eV that oscillations require for the normal ordering; this tension is open (A8). DUNE began underground installation in May 2026 and expects first far-site data near 2030; the Hyper-Kamiokande cavern was finished on 31 July 2025 and operation is planned from 2028.

**Sources.** Giunti and Kim, *Fundamentals of Neutrino Physics and Astrophysics* (2007); Zuber, *Neutrino Physics* (3rd edition, 2020); Bilenky, *Introduction to the Physics of Massive and Mixed Neutrinos* (2nd edition, 2018).

**Lean.** Partial support. Physlib defines the PMNS matrix (`Physlib/Particles/NeutrinoPhysics`), and the anomaly cancellation of the Standard Model with three right-handed neutrinos, including the gauged B − L direction (`Physlib/Particles/BeyondTheStandardModel/RHN/AnomalyCancellation/PlusU1/BMinusL`). A Lean box proves that oscillation probabilities from a unitary mixing matrix sum to one, using Mathlib's unitary group. The MSW effect and the seesaw get written reasons; the seesaw formula is a matrix statement that a reader can add as an exercise.

**Links.** Uses math3:A1 Linear Algebra and math3:P7 Mathematical Statistics. Opens X4 Multi-Messenger Astrophysics.

### H9 Flavour Physics and CP Violation

```yaml
code: H9
title: Flavour Physics and CP Violation
slug: flavour-physics-and-cp-violation
shelf: H
level: research
prereqs: [H7]
math3: []
pages: 400
physh: ["Particles & Fields"]
status: planned
state: 2026-12
```

**Why read it.** Matter and antimatter behave a little differently, and that difference, written into the CKM matrix, is measured in kaon, charm and beauty decays to the percent level. You learn how the unitarity triangle is fitted, why rare decays probe energies far above the LHC, and why the CP violation of the Standard Model is far too small to explain why the universe holds matter at all.

**Milestone.** The unitarity triangle from the global CKM fit, with each side and angle tied to a measurement, and CP violation in baryon decays first observed by LHCb in 2025: A_CP = (2.45 ± 0.46 ± 0.10)% in Λb → pK⁻π⁺π⁻, 5.2 standard deviations from zero, in about 80,000 decays (Nature 643, 1223, 2025).

**Chapters.** 1 C, P and CP: how was CP violation found? The neutral kaon system and the experiment of Christenson, Cronin, Fitch and Turlay (1964). 2 The CKM matrix: why do three generations allow CP violation? Kobayashi and Maskawa (1973), the Wolfenstein parametrization and the Jarlskog invariant. 3 Meson mixing: why does a B_s meson oscillate three trillion times each second? Box diagrams and the mixing of K, D, B_d and B_s mesons. 4 CP violation in B decays: what did the B factories measure? Time-dependent asymmetries and sin 2β from BaBar and Belle (2001). 5 The weak Hamiltonian: how is QCD separated from the weak interaction? Wilson coefficients and the operator basis of H7 below the b-quark mass. 6 Hadronic inputs: where do decay constants and form factors come from? Lattice QCD averages (FLAG, from H10) and heavy quark symmetry. 7 The global fit: is the triangle closed? The fits of the CKMfitter and UTfit groups, and the |V_ub| and |V_cb| puzzles. 8 Rare decays: how do loops reach high scales? B_s → μ⁺μ⁻ (CMS and LHCb, Nature 2015), b → sγ and K → πνν̄ (NA62 and KOTO). 9 Lepton flavour universality: are the electron, muon and tau copies of each other? The rise and fall of R(K) (LHCb, 2022) and the persistent R(D) and R(D*) tension. 10 Charged lepton flavour violation: can a muon turn into an electron? MEG II, Mu3e and the muon-to-electron conversion experiments. 11 Charm and baryons: where is CP violation still new? Charm CP violation (LHCb, 2019) and baryon CP violation (LHCb, 2025). 12 Matter and antimatter in the universe: why is CP violation in the Standard Model not enough? The Sakharov conditions and baryogenesis recalled from A10, the size of the Jarlskog invariant against what baryogenesis needs, and new sources of CP violation in H12.

**Experiments.** Real data: the averages of the Heavy Flavor Averaging Group (HFLAV); the PDG reviews of the CKM matrix; LHCb open data on the CERN Open Data Portal (including the B → hhh samples of the LHCb masterclass) and LHCb papers on HEPData; the LHCb charm CP violation result (PRL 122, 211803, 2019); the LHCb baryon CP violation result (arXiv:2503.16954; Nature 643, 1223, 2025) and the 2026 evidence at 3.9 standard deviations in Λb decays to J/ψ with a proton and a pion or kaon; the B factory results of BaBar and Belle; the first results of Belle II. Historic data: the 1964 kaon paper.

**Simulations.** `ckmfit`: a χ² fit of the Wolfenstein parameters to |V_us|, |V_cb|, |V_ub|, sin 2β, Δm_d/Δm_s and ε_K; check: ρ̄ and η̄ agree with the PDG fit within errors. `kaons`: the neutral kaon two-state system with CP violation; check: the K_S and K_L lifetimes and the interference pattern of K → ππ against the measured values. `bsmix`: time-dependent B_s oscillations with tagging dilution and decay-time resolution; check: a fit to toy data returns the input Δm_s and its expected error. `acp`: a raw asymmetry corrected for production and detection asymmetries; check: on toy data the corrected asymmetry returns the input, and its error scales as 1/√N. `jarlskog`: the Jarlskog invariant; check: invariance under rephasing of the quark fields, and a value near 3 × 10⁻⁵. `dalitz`: amplitude model of a three-body decay with resonances; check: the Dalitz plot boundary and a uniform distribution for constant amplitude.

**Recent research.** LHCb observed CP violation in charm decays in 2019 and in baryon decays in 2025. The anomalies in b → sμμ ratios R(K) that drove much of the 2014 to 2021 literature went away in the LHCb analysis of 2022, which found values consistent with lepton universality; this history is a case study in chapter 9. The R(D) and R(D*) ratios still differ from the Standard Model at about three standard deviations in the HFLAV averages. The inclusive and exclusive determinations of |V_cb| and |V_ub| still disagree. CERN endorsed the "middle" scenario of the LHCb Upgrade II on 14 April 2025; technical design reports are due by the end of 2026, construction is planned for 2027 to 2033, and Run 5 data from 2036. Belle II at SuperKEKB is collecting data toward its design sample.

**Sources.** Branco, Lavoura and Silva, *CP Violation* (1999); Bigi and Sanda, *CP Violation* (2nd edition, 2009); Buras, *Gauge Theory of Weak Decays* (2020).

**Lean.** Good support for the algebra of mixing. Physlib defines the CKM matrix, its rows and unitarity relations, the phase freedom of the quark fields, the invariants (including the Jarlskog invariant) and the standard parametrization (`Physlib/Particles/FlavorPhysics/CKMMatrix`). Lean boxes in chapter 2 state the rephasing invariance of J and the unitarity triangle relations, by reference to Physlib. The neutral meson system is a 2 × 2 non-Hermitian matrix problem; its eigenvalues are a Lean box with Mathlib matrices. The fit and the hadronic inputs have no formal support.

**Links.** Uses math3:A1 Linear Algebra and math3:P7 Mathematical Statistics. Opens H19 Precision Tests of the Standard Model.

### H10 QCD, Hadrons and Lattice Field Theory

```yaml
code: H10
title: QCD, Hadrons and Lattice Field Theory
slug: qcd-hadrons-and-lattice-field-theory
shelf: H
level: research
prereqs: [H4, F11]
math3: []
pages: 480
physh: ["Particles & Fields", "Nuclear Physics"]
status: planned
state: 2026-12
```

**Why read it.** Almost all the mass of visible matter comes from the energy of quarks and gluons bound in protons and neutrons, and the only way to compute it from first principles is to put QCD on a lattice and run it on the largest computers. You learn the methods of lattice QCD and of perturbative QCD at colliders, the structure of hadrons, and the exotic states found since 2003. You also learn how lattice QCD changed the muon g-2 puzzle.

**Milestone.** The light hadron spectrum from lattice QCD (Dürr and others, Science, 2008) and the leading hadronic vacuum polarization contribution to the muon g-2 from the lattice (BMW, Nature, 2021), which the 2025 White Paper of the Muon g-2 Theory Initiative adopted as its standard.

**Chapters.** Part I QCD in the continuum. 1 The QCD Lagrangian: what symmetries does it have? Colour, flavour, chiral symmetry and its breaking, and the U(1) axial anomaly. 2 Partons: what is inside a proton? Factorization, parton distributions, the DGLAP equations and the combined HERA data (2015). 3 Jets and precision QCD: how are LHC cross-sections computed? NLO and NNLO methods, subtraction, and the Higgs cross-section at N3LO (Anastasiou and others, 2015). Part II QCD on a lattice. 4 Lattice gauge theory in practice: how do you simulate quarks? Wilson, staggered and domain-wall fermions, the hybrid Monte Carlo method (from F6) and the continuum limit. 5 The hadron spectrum: can the proton mass be computed? Correlators, effective masses, scale setting and finite-volume effects. 6 Hadron structure: where do the proton spin and radius come from? Form factors, moments of parton distributions and the proton spin decomposition. 7 Lattice results for the Standard Model: how does the lattice help flavour physics and g-2? Decay constants, form factors, quark masses and the hadronic vacuum polarization. Part III Hadrons and hot QCD. 8 Exotic hadrons: are there hadrons with four or five quarks? The X(3872) (Belle, 2003), the LHCb pentaquarks (2015) and the doubly charmed T_cc⁺ (2021). 9 Scattering on the lattice: how do you get resonances from a finite box? The Lüscher method. 10 QCD at high temperature: when do hadrons melt? The crossover near 156 MeV (HotQCD, 2019), the equation of state and the link to H13. 11 The sign problem: why is dense QCD so hard? The sign problem in general is in C14; here, finite baryon density, neutron stars (A16) and the search for a critical point. 12 New methods: what will computers do next? Gradient flow, machine-learned samplers (Albergo, Kanwar and Shanahan, 2019) and quantum simulation of gauge theories (Q14).

**Experiments.** Real data: the combined HERA deep inelastic scattering data (2015); jet and Drell-Yan data from ATLAS and CMS on HEPData; the e⁺e⁻ → hadrons cross-sections used for the data-driven hadronic vacuum polarization, including the CMD-3 data (2023) that conflict with earlier experiments; the LHCb pentaquark and T_cc⁺ papers; hadron masses from PDG; lattice averages from the Flavour Lattice Averaging Group (FLAG). Public lattice data: gauge ensembles and correlators released through the International Lattice Data Grid.

**Simulations.** `hmc`: hybrid Monte Carlo for lattice QED in two dimensions (the Schwinger model) with two flavours of Wilson fermions; check: the leapfrog integrator is reversible to rounding error, the acceptance rate falls as the step size grows, and with the fermions switched off the mean plaquette matches the exact result of the two-dimensional pure gauge theory. `su3pot`: quenched SU(3) on a small four-dimensional lattice with Wilson loops; check: a static potential that rises linearly at large distance, and a Sommer scale r₀ in lattice units that falls as β rises. `effmass`: effective masses and fits with excited states; check: on synthetic correlators the program returns the input masses. `dglap`: leading-order DGLAP evolution; check: the momentum sum rule holds at all scales, and the evolved distributions agree with a public LHAPDF set within the leading-order error. `hrg`: the hadron resonance gas pressure from the PDG list; check: agreement with the HotQCD equation of state below about 150 MeV. `luscher`: the Lüscher quantization condition for two particles in a box; check: the energy shift for a weak interaction against the perturbative formula.

**Recent research.** The BMW collaboration computed the hadronic vacuum polarization of the muon g-2 on the lattice in 2021, and other groups confirmed the result in the window observables; the 2025 White Paper (Physics Reports 1143, 2025) uses the lattice value, which agrees with the measurement, while the data-driven value from e⁺e⁻ data differs from the measurement by more than five standard deviations. The conflict between CMD-3 and earlier e⁺e⁻ data is unresolved. LHCb has found pentaquarks (2015) and the T_cc⁺ (2021), and the nature of these states (compact or molecular) is open. Machine-learned samplers for lattice field theory have been developed since 2019. The final RHIC collisions took place on 6 February 2026, and the Electron-Ion Collider at Brookhaven expects science in the early to mid 2030s, with the proton spin and the gluon structure of nuclei as main goals.

**Sources.** Gattringer and Lang, *Quantum Chromodynamics on the Lattice* (2010); Ellis, Stirling and Webber, *QCD and Collider Physics* (1996); Montvay and Münster, *Quantum Fields on a Lattice* (1994).

**Lean.** Partial support. Physlib starts lattice field theory in `Physlib/LatticeQFT`, and PhyslibAlpha has Wilson loops (`PhyslibAlpha/LatticeQFT/WilsonLoop`). SU(3) and the Gell-Mann matrices are in `Physlib/Mathematics/Groups/SpecialUnitary`. A Lean box proves that the Wilson plaquette action on a finite lattice is gauge invariant. The hybrid Monte Carlo method rests on detailed balance, which a box states with Mathlib's Markov kernels; the continuum limit and the existence of QCD have no formal support.

**Links.** Uses math3:C13 Monte Carlo Methods, math3:G12 Lie Groups and math3:P7 Mathematical Statistics. Opens H13 Heavy-Ion Collisions and the Quark-Gluon Plasma.

### H11 The Higgs Boson and Collider Physics

```yaml
code: H11
title: The Higgs Boson and Collider Physics
slug: the-higgs-boson-and-collider-physics
shelf: H
level: research
prereqs: [H4, H6, E9]
math3: []
pages: 420
physh: ["Particles & Fields", "Accelerators & Beams"]
status: planned
state: 2026-12
```

**Why read it.** The Higgs boson is the only elementary scalar known, and its couplings decide the masses of all other particles and perhaps the fate of the vacuum. You learn how its mass, width and couplings are measured at the LHC, why its self-coupling is the main target of the High-Luminosity LHC, and how the next collider was chosen in 2025 and 2026.

**Milestone.** The Higgs boson profile in 2026: the mass (125.11 ± 0.11 GeV from ATLAS; 125.04 ± 0.12 GeV from the CMS four-lepton channel), the couplings in the κ framework, the width from off-shell production, evidence for decays to muons and to Zγ, and the limits on the self-coupling from Higgs pair production (−0.71 < κ_λ < 6.1 in the ATLAS and CMS Run 2 combination of 2025).

**Chapters.** 1 The collider as an instrument: what limits how many Higgs bosons you get? Luminosity, pile-up and the LHC (beam physics recalled from E9). 2 Production: how is a Higgs boson made? Gluon fusion, vector-boson fusion, associated production with W, Z and top quarks, and the theory errors. 3 Decays and discovery: why were photons and four leptons the first channels? The discovery of 4 July 2012 and its statistics. 4 Mass, spin and width: how do you measure a width of 4 MeV with a resolution of 1 GeV? The mass in the clean channels, spin-parity tests and off-shell production (CMS, Nature Physics 18, 1329, 2022). 5 Couplings: does the Higgs boson couple to mass? The κ framework, simplified template cross-sections, and t t̄ H and H → b b̄ (2018). 6 Rare decays: can the Higgs boson couple to the second generation? H → μμ, H → Zγ (ATLAS and CMS, 2023) and the search for H → c c̄. 7 The self-coupling: what is the shape of the Higgs potential? Higgs pair production, the κ_λ and κ_2V limits and the HL-LHC prospects. 8 The top quark and the vacuum: is the electroweak vacuum stable? Top mass measurements and the running of the quartic coupling (Degrassi and others, 2012; Buttazzo and others, 2013). 9 More Higgs bosons: is there more than one? Two-Higgs-doublet models, heavy scalars and exotic decays. 10 The theory toolkit: how is an LHC event simulated? Parton showers, matching, NNLO and the event generators. 11 The High-Luminosity LHC: what will 3000 fb⁻¹ give? The schedule, pile-up of up to 200, and the projected precision. 12 The next collider: which machine after the LHC? FCC-ee, CEPC, linear colliders and a muon collider, and the decisions of 2025 and 2026.

**Experiments.** Real data: the ATLAS and CMS Higgs papers and their HEPData records; the ATLAS H → μμ results (3.4 standard deviations, PRL 135, 231802, 2025; 4.3 standard deviations with Run 2 and 307 fb⁻¹ of Run 3 data, December 2026, arXiv:2612.11444); the ATLAS and CMS Run 2 Higgs pair combination (2025): −0.71 < κ_λ < 6.1, 0.73 < κ_2V < 1.3 and a cross-section below 2.5 times the Standard Model; the ATLAS bound on the Higgs width of 160 MeV from four-top production. Open data: the CMS Higgs to four-lepton and ATLAS diphoton open data. Reference: the *Handbook of LHC Higgs Cross Sections: 4* (2016); the FCC Feasibility Study report (31 March 2025); the CEPC technical design reports.

**Simulations.** `diphoton`: a diphoton bump hunt in ATLAS open data with a smooth background fit; check: a peak near 125 GeV and a local significance close to the published value for that data set. `kappa`: a fit of coupling modifiers to the published signal strengths; check: the central values and errors of the published κ fit within rounding when the published correlations are used. `hh`: leading-order gluon-fusion Higgs pair production with box and triangle diagrams; check: the destructive interference at κ_λ = 1, and a cross-section that is a quadratic function of κ_λ. `vacuum`: two-loop running of the Higgs quartic coupling with the top Yukawa coupling and α_s; check: for central masses the coupling turns negative near 10¹⁰ to 10¹¹ GeV, as Buttazzo and others (2013) found. `offshell`: the ratio of off-shell to on-shell production in ZZ; check: the off-shell rate scales with the product of couplings and not with their ratio to the width. `lumi`: luminosity from beam parameters; check: the LHC design value of 10³⁴ cm⁻² s⁻¹ from the design bunch parameters.

**Recent research.** ATLAS and CMS observed the Higgs decays to τ pairs, to b quarks and the t t̄ H mode by 2018, saw evidence for H → Zγ in 2023 and for H → μμ in 2020 (CMS) and 2025 to 2026 (ATLAS). CMS found evidence for off-shell Higgs production in 2022. The self-coupling is still weakly bound. Run 3 of the LHC ended on 27 June 2026; Long Shutdown 3 lasts about 47 months, and Run 4 of the High-Luminosity LHC is due in June 2030 with a peak luminosity of 5 × 10³⁴ cm⁻² s⁻¹ or more, running into the early 2040s. The FCC Feasibility Study (31 March 2025) proposed a 90.7 km ring with 8 surface sites and 4 experiments, with FCC-ee at a cost of CHF 15.3 billion and operation from the mid to late 2040s. The European Strategy Group recommended FCC-ee in December 2025; the CERN Council updated the Strategy on 22 May 2026 in Budapest, with the High-Luminosity LHC as top priority and a decision on FCC-ee targeted for 2028. The CEPC reference technical design was completed in October 2025, was not included in China's 15th Five-Year Plan, and may be submitted again in 2030 unless the FCC is approved first. The US P5 report (December 2023) recommended research on a muon collider.

**Sources.** Djouadi, *The Anatomy of Electroweak Symmetry Breaking, Tome I* (Physics Reports, 2008); LHC Higgs Cross Section Working Group, *Handbook of LHC Higgs Cross Sections: 4* (2016); Campbell, Huston and Krauss, *The Black Book of Quantum Chromodynamics* (2017).

**Lean.** Partial support. Physlib has the Higgs field and its potential (`Physlib/Particles/StandardModel/HiggsBoson`) and the two-Higgs-doublet potential with its Gram matrix (`Physlib/Particles/BeyondTheStandardModel/TwoHDM`), with an effective potential in `PhyslibAlpha`. Lean boxes state the minimum of the Higgs potential, the relation m_H² = 2λv², and the condition that the 2HDM potential is bounded from below. Cross-sections, parton showers and the fits have no formal support.

**Links.** Uses math3:P7 Mathematical Statistics and math3:C13 Monte Carlo Methods. Opens no other volume; it is a leaf of the shelf.

### H12 Beyond the Standard Model

```yaml
code: H12
title: Beyond the Standard Model
slug: beyond-the-standard-model
shelf: H
level: research
prereqs: [H7]
math3: []
pages: 450
physh: ["Particles & Fields", "Gravitation, Cosmology & Astrophysics"]
status: planned
state: 2026-12
```

**Why read it.** The Standard Model cannot be the end: it has no dark matter, no reason for the matter-antimatter asymmetry, no neutrino masses in its minimal form, and a Higgs mass that is not protected from large corrections. You learn the main ideas for what lies beyond, the evidence for and against each, and how a claim of new physics is tested and, most of the time, retired.

**Milestone.** A map of new-physics ideas against the data of 2026: for each idea (grand unification, supersymmetry, compositeness, extra dimensions, axions, dark sectors, leptogenesis), the measurement that sets its tightest limit and the experiment of the next decade that could find it.

**Chapters.** 1 The reasons to look: what does the Standard Model not explain? The hierarchy problem, naturalness, dark matter, the baryon asymmetry, neutrino masses and the strong CP problem. 2 Grand unification: do the forces meet? SU(5) (Georgi and Glashow, 1974), SO(10) and Pati-Salam, gauge coupling unification and proton decay limits from Super-Kamiokande. 3 Supersymmetry at colliders: where are the superpartners? The MSSM, its signatures and the LHC limits. 4 Composite Higgs and extra dimensions: is the Higgs boson made of something? Pseudo-Goldstone Higgs bosons, large extra dimensions (1998) and warped extra dimensions (Randall and Sundrum, 1999). 5 Axions: why is the neutron electric dipole moment so small? The Peccei-Quinn mechanism (1977), the QCD axion and axion-like particles, with haloscopes recalled from A13. 6 Dark matter models: what particle could the dark matter be? WIMPs, axions, sterile neutrinos and hidden sectors (the experimental program is in X5 and A13). 7 Leptogenesis: can neutrino masses explain the matter in the universe? Leptogenesis (Fukugita and Yanagida, 1986) in the seesaw model, with the Sakharov conditions and electroweak baryogenesis recalled from A10. 8 Neutrino mass models: how do neutrinos get mass? Seesaw types I to III and radiative models. 9 Light new particles: can new physics hide at low energy? Dark photons, beam dumps, and the X17 case. 10 How anomalies end: what can be learned from false alarms? The 750 GeV diphoton excess (2015 to 2016), R(K) and the muon g-2 story. 11 Naturalness after the LHC: was the hierarchy problem the wrong question? Fine-tuning measures, the relaxion and anthropic arguments. 12 Strategy: which experiments will decide? Future colliders, electric dipole moments, clocks and cosmological surveys.

**Experiments.** Real data: LHC search results on HEPData with their likelihoods where published; proton decay limits from Super-Kamiokande; axion limits compiled in the public AxionLimits repository; the ADMX results, which reached the sensitivity of the DFSZ axion model in a narrow mass window in 2018; the X17 history: the ATOMKI beryllium-8 anomaly (2016), no signal in MEG II (2025), and a modest excess near 16.9 MeV in PADME (JHEP 11 (2025) 007), which is unresolved; the ATLAS and CMS diphoton data of 2015 and 2016 as a case study of a statistical fluctuation; the neutron electric dipole moment (PSI, 2020).

**Simulations.** `gut`: one-loop running of the three gauge couplings in the Standard Model and in the MSSM; check: the three couplings do not meet in the Standard Model, and in the MSSM they meet within errors near 2 × 10¹⁶ GeV. `axion`: the QCD axion mass and photon coupling as functions of f_a; check: m_a ≈ 5.7 μeV × (10¹² GeV/f_a), and the KSVZ and DFSZ lines on the published limit plot. `recast`: cut-and-count reinterpretation of a published LHC search with its HEPData efficiencies; check: the published expected limit for the benchmark model within about 20%. `lee`: the look-elsewhere effect for a scan in mass; check: on toy data the global significance of the largest local excess matches the trials-factor formula of Gross and Vitells (2010). `leptogenesis`: Boltzmann equations for the decay of the lightest heavy neutrino; check: the efficiency factor as a function of the washout parameter against the published curves of Buchmüller, Di Bari and Plümacher (2005).

**Recent research.** The LHC found no superpartners, no extra dimensions and no new resonances through Run 3, which pushed simple supersymmetric models above the TeV scale and turned attention to light, weakly coupled sectors and to precision. The 750 GeV diphoton excess (2015) disappeared with more data in 2016. The muon g-2 puzzle has moved from new physics to the hadronic theory (H19). Axion searches have grown fast, with haloscopes, helioscopes and nuclear clocks. The X17 anomaly is unresolved in 2026. The W mass of CDF (2022) is in tension with ATLAS and CMS (H4). The DESI results on dark energy (X5) brought renewed work on light scalar fields.

**Sources.** Martin, *A Supersymmetry Primer* (1997, revised 2016); Ross, *Grand Unified Theories* (1984); Marsh, *Axion Cosmology* (Physics Reports, 2016).

**Lean.** Good support for model building. Physlib has the Georgi-Glashow SU(5), Pati-Salam and Spin(10) models (`Physlib/Particles/BeyondTheStandardModel/GeorgiGlashow`, `PatiSalam`, `Spin10`), with the embedding of the Standard Model gauge group into SU(5) in PhyslibAlpha; the two-Higgs-doublet model; the anomaly cancellation of the Standard Model with right-handed neutrinos and an extra U(1) (`Physlib/Particles/BeyondTheStandardModel/RHN`); and the anomaly cancellation of the MSSM with right-handed neutrinos (`Physlib/Particles/SuperSymmetry/MSSMNu`). Lean boxes in chapters 2 and 3 state these results. Running couplings, relic abundances and limits have no formal support.

**Links.** Uses math3:A9 Lie Algebras, math3:G12 Lie Groups and math3:P7 Mathematical Statistics. Opens X5 The Dark Sector across Physics and X9 Open Problems of Physics in 2026.

### H13 Heavy-Ion Collisions and the Quark-Gluon Plasma

```yaml
code: H13
title: Heavy-Ion Collisions and the Quark-Gluon Plasma
slug: heavy-ion-collisions-and-the-quark-gluon-plasma
shelf: H
level: research
prereqs: [H10, T3]
math3: []
pages: 380
physh: ["Nuclear Physics", "Fluid Dynamics", "Accelerators & Beams"]
status: planned
state: 2026-12
```

**Why read it.** For a few microseconds after the Big Bang the universe was filled with free quarks and gluons, and colliders now make small drops of that matter by smashing heavy nuclei together. You learn how ion beams are made and collided, why the drop flows like a nearly perfect liquid, how jets lose energy in it, and how its viscosity is read from the data with Bayesian methods.

**Milestone.** The near-perfect fluid: the ratio of shear viscosity to entropy density of the quark-gluon plasma extracted from measured flow harmonics by a Bayesian fit of a hydrodynamic model (Bernhard, Moreland and Bass, Nature Physics, 2019), compared with the value 1/4π from holography (Kovtun, Son and Starinets, 2005; derivation in X2).

**Chapters.** 1 Heavy-ion colliders: how do you collide lead nuclei at 5 TeV per nucleon pair? Ion sources, stripping, the RHIC and LHC ion programs, ion-beam luminosity and its limits (beam physics recalled from E9). 2 Geometry: how central was a collision? The Glauber model, participants, binary collisions and centrality classes. 3 The hot QCD medium: what does the lattice say about the plasma? The crossover, the equation of state and the speed of sound (from H10). 4 Relativistic hydrodynamics: how can a drop of 10⁻¹⁴ m behave as a fluid? Ideal and viscous relativistic hydrodynamics, second-order theories and Bjorken flow. 5 Collective flow: why does the plasma remember the shape of the collision? Elliptic and higher harmonics, cumulants and the perfect-fluid announcements at RHIC (2005). 6 Bayesian inference: how is a viscosity extracted from data? Model emulators, Markov chain Monte Carlo (from F6) and the temperature dependence of η/s and ζ/s. 7 Jet quenching: how does a fast parton lose energy in the plasma? Radiative and collisional loss, dijet asymmetry at the LHC (ATLAS and CMS, 2010) and jet substructure. 8 Heavy quarks and quarkonium: does the plasma melt the J/ψ? Debye screening (Matsui and Satz, 1986), regeneration and the sequential suppression of the Υ states. 9 Small systems: can a proton-lead collision make a fluid? The ridge in high-multiplicity proton collisions (CMS, 2010) and the oxygen and neon runs of 2025. 10 The phase diagram: is there a critical point? The RHIC beam energy scan and net-proton fluctuations. 11 Imaging nuclei with collisions: can a collision see the shape of a nucleus? Nuclear deformation from flow (STAR, Nature, 2024), the initial state and the Electron-Ion Collider.

**Experiments.** Real data: flow, spectra and jet measurements of ALICE, ATLAS, CMS, LHCb, STAR and PHENIX on HEPData; ALICE open data on the CERN Open Data Portal; the oxygen-oxygen and neon-neon run of July 2025 (ALICE, arXiv:2509.06428); the STAR imaging of nuclear shapes (Nature, 2024); the RHIC beam energy scan results; lattice equation of state tables of the HotQCD and Wuppertal-Budapest collaborations. Reference: public Bayesian analysis codes and model outputs of the JETSCAPE collaboration.

**Simulations.** `glauber`: Monte Carlo Glauber model; check: for lead-lead collisions at 5.02 TeV with the published nucleon-nucleon cross-section, the mean numbers of participants and of binary collisions in each centrality class agree with the published ALICE tables. `bjorken`: Bjorken flow with shear viscosity; check: in the ideal case T falls as τ^(−1/3) for a conformal equation of state, and viscosity slows the cooling by the amount of the first-order formula. `cumulants`: flow cumulants on toy events with nonflow; check: the four-particle cumulant returns the input v₂ while the two-particle cumulant is biased by the added nonflow. `hydro2d`: a 2+1 dimensional viscous hydrodynamics code; check: the Gubser flow, an exact solution of conformal hydrodynamics, to rounding error at the stated grid resolution. `emulator`: a Gaussian-process emulator and MCMC fit of a toy model; check: the posterior covers the true parameters at the stated rate in repeated trials. `quench`: a toy model of radiative energy loss with path-length dependence; check: R_AA in central and peripheral collisions follows the L² scaling built into the model.

**Recent research.** Bayesian global fits since 2016 have turned the statement "near-perfect fluid" into a temperature-dependent η/s with error bands, close to 1/4π near the crossover. Collective flow seen in proton-proton and proton-lead collisions raised the question of the smallest droplet that behaves as a fluid; the oxygen and neon runs of the LHC in July 2025 were designed to test it with light nuclei of different shapes. STAR showed in 2024 that flow measurements can image the deformation of uranium nuclei. The final RHIC collisions took place on 6 February 2026, ending 25 years of operation; the Electron-Ion Collider will be built in the RHIC tunnel, with science expected in the early to mid 2030s. The existence and location of a QCD critical point are open.

**Sources.** Yagi, Hatsuda and Miake, *Quark-Gluon Plasma* (2005); Florkowski, *Phenomenology of Ultra-Relativistic Heavy-Ion Collisions* (2010); Romatschke and Romatschke, *Relativistic Fluid Dynamics In and Out of Equilibrium* (2019).

**Lean.** Little support. Physlib has non-relativistic fluid dynamics up to the Navier-Stokes equations (`Physlib/FluidDynamics/CauchyFlow`), but no relativistic hydrodynamics. A Lean box proves that Bjorken's solution satisfies the ideal relativistic equations, using Mathlib's derivatives; the units of every displayed equation are checked with `Physlib/Units`. Second-order hydrodynamics and the Glauber model get a written reason.

**Links.** Uses math3:C13 Monte Carlo Methods and math3:P7 Mathematical Statistics. Opens no other volume; it connects to X2 Holography for the 1/4π value.

### H14 Conformal Field Theory

```yaml
code: H14
title: Conformal Field Theory
slug: conformal-field-theory
shelf: H
level: research
prereqs: [H3, T4]
math3: [math3:X15]
pages: 450
physh: ["Particles & Fields", "Statistical Physics & Thermodynamics"]
status: planned
state: 2026-12
```

**Why read it.** At a critical point, and at the fixed points of the renormalization group, physics looks the same at all scales, and the extra symmetry of conformal invariance often fixes the theory almost completely. You learn the exact solution of two-dimensional critical models, the conformal bootstrap that gives the most precise critical exponents known for the three-dimensional Ising model, and the role of conformal field theories as the building blocks of quantum field theory and of holography.

**Milestone.** The three-dimensional Ising critical exponents from the numerical conformal bootstrap (Kos, Poland, Simmons-Duffin and Vichi, 2016), ν ≈ 0.62997 and η ≈ 0.03630, compared with Monte Carlo and with experiments on liquid-gas and binary-mixture critical points, together with the exact solution of the two-dimensional Ising model as the minimal model with central charge 1/2 (Belavin, Polyakov and Zamolodchikov, 1984).

**Chapters.** Part I Two dimensions. 1 Scale and conformal invariance: when does scale invariance imply conformal invariance? The stress tensor, the conformal group and primary operators. 2 Two-dimensional CFT: why is the conformal group infinite in two dimensions? The Virasoro algebra, the central charge and the operator product expansion. 3 Minimal models: why is the Ising model exactly solvable? Kac determinant, null states, fusion rules and the critical exponents of the Ising and Potts models. 4 The torus: what does modular invariance fix? Partition functions, the Cardy formula (1986) and the counting of states. 5 The c-theorem: can a flow go uphill? Zamolodchikov's theorem (1986) and its four-dimensional version, the a-theorem (Komargodski and Schwimmer, 2011). Part II Higher dimensions. 6 CFT in d dimensions: what data define a CFT? Operators, the OPE, conformal blocks and radial quantization. 7 The bootstrap idea: can consistency alone fix a theory? Crossing symmetry, unitarity bounds and the method of Rattazzi, Rychkov, Tonni and Vichi (2008). 8 The numerical bootstrap: how were the Ising exponents computed? Semidefinite programming (SDPB, 2015), islands in parameter space and the 3D Ising results. 9 O(N) models and helium: does the bootstrap agree with the space shuttle? The O(2) bootstrap (Chester and others, 2020) against the specific-heat measurement of Lipa and others (2003), a tension of about 8 standard deviations. 10 The analytic bootstrap: what do large spins know? Lightcone bootstrap and the Lorentzian inversion formula (Caron-Huot, 2017). 11 Large N and supersymmetric CFTs: which CFTs have gravity duals? Generalized free fields, N = 4 super Yang-Mills and integrability (holography itself in X2). 12 Conformal field theory in the laboratory: where is conformal symmetry measured? Critical points, quantum critical spin chains, defects and boundaries, and the fuzzy sphere method (2023).

**Experiments.** Real data: critical exponents of liquid-gas critical points and binary liquid mixtures from the published compilations (the reviews of Pelissetto and Vicari, 2002); the specific-heat exponent of helium-4 at the λ point measured in microgravity on the space shuttle (Lipa and others, Physical Review B 68, 174518, 2003); the quantum critical Ising chain in cobalt niobate, where neutron scattering found the E8 mass spectrum predicted by Zamolodchikov (Coldea and others, Science, 2010); the bootstrap data tables published with the 3D Ising and O(N) papers. Reference: Monte Carlo exponents of Hasenbusch for the 3D Ising universality class.

**Simulations.** `kac`: the Kac table and fusion rules of the minimal models; check: the Ising model has central charge 1/2 and primary dimensions 0, 1/16 and 1/2, and the tricritical Ising model has central charge 7/10. `transfer`: transfer matrices of the 2D Ising model on cylinders of width up to 20; check: the central charge from the finite-size free energy is 1/2 within 1%, and the gaps give the scaling dimensions 1/8 and 1. `blocks`: conformal blocks in two and four dimensions in closed form (Dolan and Osborn, 2001) and by recursion; check: the two methods agree to rounding error. `lpboot`: a linear-programming bootstrap of a one-dimensional or two-dimensional four-point function; check: the bound on the gap tightens as more derivatives are used, and in two dimensions it shows a kink near the Ising point. `wolff3d`: Wolff cluster Monte Carlo of the 3D Ising model with finite-size scaling (cluster methods homed in T4); check: ν and η within a few parts in a thousand of the bootstrap values. `e8`: the E8 mass ratios of the perturbed Ising field theory; check: the ratio of the two lightest masses is the golden ratio, as Coldea and others measured.

**Recent research.** The numerical bootstrap became a precision tool after SDPB (2015): the 3D Ising exponents of 2016 are more precise than any Monte Carlo result, and later work extended the method to O(N) models, fermions and gauge theories. The O(2) bootstrap of 2020 confirmed earlier Monte Carlo results and left an 8-standard-deviation tension with the helium-4 space shuttle measurement, which is unresolved. The analytic bootstrap gave large-spin expansions that work down to spin two. In 2023 Zhu, Han, Huffman, Hofmann and He studied the 3D Ising transition on a fuzzy sphere (Physical Review X 13, 021009) and found conformal symmetry and operator dimensions from a small number of electrons. Whether the a-theorem extends to six dimensions, and which CFTs exist in dimensions above four, are open.

**Sources.** Di Francesco, Mathieu and Sénéchal, *Conformal Field Theory* (1997); Poland, Rychkov and Vichi, *The Conformal Bootstrap: Theory, Numerical Techniques, and Applications* (Reviews of Modern Physics, 2019); Rychkov, *EPFL Lectures on Conformal Field Theory in D ≥ 3 Dimensions* (2016).

**Lean.** Little support. The only conformal field theory content in Physlib is in `PhyslibAlpha/QFT/ConformalFieldTheory/TwistedFermion`, which computes the Casimir energy of a twisted free fermion with a spectral zeta function. Physlib has no Virasoro algebra. A Lean box states the Casimir energy result by reference to PhyslibAlpha; another checks the Kac formula for the Ising primaries as rational arithmetic. Conformal blocks, crossing symmetry and the bootstrap bounds are numerical and get a written reason.

**Links.** Uses math3:N5 Complex Analysis, math3:A9 Lie Algebras and math3:N23 Special Functions, Asymptotics and Approximation; math3:X15 Vertex Algebras and Moonshine gives the mathematical theory of chiral algebras. Opens X2 Holography.

### H15 Scattering Amplitudes

```yaml
code: H15
title: Scattering Amplitudes
slug: scattering-amplitudes
shelf: H
level: research
prereqs: [H3]
math3: [math3:A30]
pages: 400
physh: ["Particles & Fields", "Gravitation, Cosmology & Astrophysics"]
status: planned
state: 2026-12
```

**Why read it.** Feynman diagrams for six gluons give thousands of terms, yet the answer for the simplest helicities fits on one line. You learn the methods that explain this: spinor helicity, on-shell recursion, unitarity and the double copy, which writes gravity as the square of gauge theory. These methods now give the high-precision predictions for the LHC and the waveforms that gravitational-wave detectors compare with data.

**Milestone.** Three results computed in full: the Parke-Taylor formula for maximally helicity-violating gluon amplitudes (1986) derived by BCFW recursion (2005); a gravity amplitude obtained as the double copy of gauge amplitudes (Kawai, Lewellen and Tye, 1986; Bern, Carrasco and Johansson, 2008); and the conservative two-body Hamiltonian of general relativity at third post-Minkowskian order from amplitudes (Bern and others, Physical Review Letters, 2019).

**Chapters.** 1 Why amplitudes? Why do Feynman diagrams hide simple answers? The six-gluon example and on-shell methods. 2 Spinor helicity: what is the best variable for a massless particle? Spinors, little group scaling and the Schouten identity. 3 Tree amplitudes: why is the MHV amplitude one term? Colour ordering, the Parke-Taylor formula and soft and collinear limits. 4 On-shell recursion: can amplitudes be built from smaller ones? BCFW recursion and its validity. 5 Loops from unitarity: can loop amplitudes be built from trees? Generalized unitarity and the one-loop integral basis (Bern, Dixon, Dunbar and Kosower, 1994). 6 N = 4 super Yang-Mills: why is the simplest theory so symmetric? Dual conformal symmetry, Yangian symmetry and the link to integrability. 7 Positive geometry: can an amplitude be a volume? The positive Grassmannian and the amplituhedron (Arkani-Hamed and Trnka, 2014). 8 The double copy: is gravity the square of gauge theory? KLT relations, colour-kinematics duality and the double copy of classical solutions. 9 Gravity at loop level: is N = 8 supergravity finite? Ultraviolet behaviour and the open question of finiteness. 10 Amplitudes for gravitational waves: how do particle methods give black-hole orbits? The post-Minkowskian expansion, the 3PM Hamiltonian and later orders, and comparison with numerical relativity (R7). 11 Amplitudes for the LHC: how are NNLO predictions made? Master integrals, differential equations, polylogarithms and the symbol. 12 New structures: what is still being found? Hidden zeros (2024), surfaceology (2023) and the S-matrix bootstrap.

**Experiments.** Data used: LHC cross-sections at NNLO accuracy compared with ATLAS and CMS measurements on HEPData (for example Z plus jet and diphoton production); gravitational-wave catalogues from GWOSC (from R5) and numerical relativity waveforms of the SXS catalogue (from R7) for scattering angles and binding energies. The volume is mainly theory, and its data are the predictions that experiments test.

**Simulations.** `spinors`: spinor-helicity variables for random massless momenta; check: momentum conservation, the Schouten identity and little-group scaling to rounding error. `parke`: colour-ordered gluon amplitudes from Berends-Giele recursion; check: agreement with the Parke-Taylor formula for MHV configurations up to eight gluons. `bcfw`: numerical BCFW recursion; check: agreement with Berends-Giele for the six-gluon NMHV amplitudes. `klt`: four- and five-point gravity amplitudes from the KLT relations; check: the four-graviton amplitude agrees with the known closed form, and the result is permutation symmetric. `pmangle`: the scattering angle of two masses at first and second post-Minkowskian order; check: the probe limit agrees with the expansion of the Schwarzschild geodesic, and the 2PM angle matches the published formula. `symbol`: the symbol of polylogarithms; check: the shuffle algebra and known functional identities of the dilogarithm.

**Recent research.** The amplitude method reached the 3PM order of the two-body problem in 2019 and has been pushed to higher orders since, as input to waveform models for LIGO, Virgo, KAGRA and LISA. The amplituhedron (2014) has been studied as a mathematical object; Even-Zohar, Lakrec and Tessler proved that the tree amplituhedron is triangulated by the BCFW cells (Inventiones Mathematicae, 2025). Arkani-Hamed and others introduced surfaceology (2023) and found hidden zeros of tree amplitudes (JHEP 10 (2024) 231), which link the amplitudes of different theories. The finiteness of N = 8 supergravity is open. NNLO predictions for two-to-three processes at the LHC became available after 2020 and two-loop five-point integrals were computed.

**Sources.** Elvang and Huang, *Scattering Amplitudes in Gauge Theory and Gravity* (2015); Henn and Plefka, *Scattering Amplitudes in Gauge Theories* (2014); Travaglini and others, *The SAGEX Review on Scattering Amplitudes* (Journal of Physics A, 2022).

**Lean.** Partial support for the kinematics. Physlib has SL(2,C), the Pauli matrices and Weyl spinors (`Physlib/Relativity/SL2C`, `Physlib/Relativity/PauliMatrices`, `Physlib/Relativity/Fermions`), the tools for spinor-helicity variables, and Wick contractions and four-point diagram sums in PhyslibAlpha (`PhyslibAlpha/QFT/Wick`). Lean boxes state the Schouten identity as a determinant identity in Mathlib and the map from a null four-vector to a rank-one 2 × 2 matrix. Recursion, loop integrals and positive geometry have no formal support and get a written reason.

**Links.** Uses math3:N5 Complex Analysis and math3:A1 Linear Algebra; math3:A30 Cluster Algebras gives the mathematics of the positive Grassmannian and of cluster structures in amplitudes. Opens no other volume; it connects to R5 Gravitational Waves and X1 Quantum Gravity.

### H16 Supersymmetry, Dualities and Generalized Symmetries

```yaml
code: H16
title: Supersymmetry, Dualities and Generalized Symmetries
slug: supersymmetry-dualities-and-generalized-symmetries
shelf: H
level: research
prereqs: [H3]
math3: [math3:X7, math3:F25]
pages: 450
physh: ["Particles & Fields", "Condensed Matter, Materials & Applied Physics"]
status: planned
state: 2026-12
```

**Why read it.** Strongly coupled quantum field theories are hard, but symmetries and dualities let you solve some of them exactly and constrain the rest. You learn supersymmetry as a tool, the exact solution of Seiberg and Witten, the web of dualities that relates different theories, and the new idea of generalized symmetries, which act on lines and surfaces and need not have inverses. These ideas now connect particle physics and the topological phases of condensed matter.

**Milestone.** The Seiberg-Witten solution (1994) of N = 2 SU(2) gauge theory, with the monopole and dyon points of the moduli space, and the modern view of symmetry: higher-form symmetries (Gaiotto, Kapustin, Seiberg and Willett, 2015) and non-invertible symmetries in four dimensions (Choi, Córdova, Hsin, Lam and Shao; Kaidi, Ohmori and Zheng; both 2021), with the Kramers-Wannier duality defect of the Ising model as the simplest example.

**Chapters.** Part I Supersymmetry. 1 The supersymmetry algebra: what symmetry can mix bosons and fermions? The Coleman-Mandula and Haag-Łopuszański-Sohnius theorems and supermultiplets. 2 Superspace and N = 1 theories: why are some quantities not renormalized? Chiral and vector superfields, the superpotential and holomorphy. 3 Vacua and the Witten index: when is supersymmetry broken? The Witten index (1982), F-term and D-term breaking. 4 N = 1 gauge dynamics: what happens at strong coupling? Seiberg duality (1994), the conformal window and 't Hooft anomaly matching. 5 N = 2 and Seiberg-Witten: can a strongly coupled theory be solved exactly? The prepotential, the Seiberg-Witten curve and monopole condensation as a model of confinement. 6 N = 4 and S-duality: what is electric-magnetic duality in a quantum theory? Montonen-Olive duality and the SL(2,Z) action. Part II Dualities without supersymmetry. 7 Dualities in two and three dimensions: when are two theories the same? Kramers-Wannier, bosonization, particle-vortex duality and the duality web (2016). Part III Generalized symmetries. 8 Higher-form symmetries: what symmetry acts on lines? One-form symmetries, centre symmetry and confinement, and their anomalies. 9 Anomalies as constraints: what must survive at low energy? 't Hooft anomaly matching, anomaly inflow and symmetry-protected topological phases. 10 Non-invertible symmetries: can a symmetry have no inverse? Duality defects, fusion categories, and the selection rule for π⁰ → γγ seen as a non-invertible symmetry. 11 The symmetry topological field theory: can a symmetry live in one more dimension? The SymTFT and gapped boundaries. 12 Topological twisting and localization: what exact results follow? Donaldson-Witten theory and supersymmetric localization (Pestun, 2007).

**Experiments.** The volume is mainly theory. Its contact with data: the LHC limits on superpartners (from H12); the quantum critical Ising chain in cobalt niobate (Coldea and others, Science, 2010), a material realization of the model with the Kramers-Wannier duality defect; the fractional quantum Hall states and topological order of C10, where higher-form and non-invertible symmetries act; and lattice simulations of N = 1 super Yang-Mills theory published by several groups.

**Simulations.** `susyqm`: supersymmetric quantum mechanics with a superpotential; check: the spectra of the partner Hamiltonians agree except for the ground state, and the Witten index equals the count of normalizable zero modes. `swcurve`: periods of the Seiberg-Witten curve by numerical integration; check: the weak-coupling asymptotics of a and a_D, and a_D = 0 at the monopole point. `anomaly`: 't Hooft anomaly coefficients of SU(N) SQCD and its Seiberg dual; check: the anomalies of the two theories agree for all N_f in the tested range. `kw`: exact diagonalization of the transverse-field Ising chain with periodic and twisted boundary conditions; check: the spectrum is self-dual at h = J, and the duality defect maps the sectors as the fusion rules predict. `z2gauge`: Z₂ lattice gauge theory in three dimensions by Monte Carlo; check: Wilson loops change from area law to perimeter law at the known transition, the signal of a broken one-form symmetry.

**Recent research.** Gaiotto, Kapustin, Seiberg and Willett introduced generalized global symmetries in 2015, and in 2021 two groups found non-invertible symmetries in four-dimensional gauge theories; Shao's TASI lectures (arXiv:2308.00747) review the field. These ideas give new selection rules (for example for the neutral pion decay and for axion couplings), constraints on renormalization group flows and a common language for particle physics and topological order. The symmetry topological field theory gives a classification of gapped phases with a given symmetry. Supersymmetric localization and the bootstrap give exact results that check one another.

**Sources.** Terning, *Modern Supersymmetry* (2006); Wess and Bagger, *Supersymmetry and Supergravity* (2nd edition, 1992); Tachikawa, *N=2 Supersymmetric Dynamics for Pedestrians* (2014); Shao, *What's Done Cannot Be Undone: TASI Lectures on Non-Invertible Symmetries* (2023).

**Lean.** Partial support. Physlib has N = 1 supersymmetric theories with superpotentials (`Physlib/Particles/SuperSymmetry/N1`), the SU(5) charge spectra of supersymmetric GUTs (`Physlib/Particles/SuperSymmetry/SU5`) and the anomaly cancellation of the MSSM (`Physlib/Particles/SuperSymmetry/MSSMNu`). The topological field theory folder (`Physlib/QFT/TopologicalFieldTheory`) holds only an outline of the Atiyah-Segal axioms. Mathlib has monoidal and braided categories (`Mathlib/CategoryTheory/Monoidal`), the language of fusion rules; a Lean box states the Ising fusion rules. The Seiberg-Witten solution and dualities get a written reason.

**Links.** Uses math3:G12 Lie Groups and math3:G11 Characteristic Classes; math3:G21 Gauge Theory, math3:X7 Topological Field Theory and math3:F25 Tensor Categories give the mathematics at research level. Opens H17 String Theory and X8 Topology across Physics.

### H17 String Theory

```yaml
code: H17
title: String Theory
slug: string-theory
shelf: H
level: research
prereqs: [H16, R3]
math3: [math3:X5]
pages: 500
physh: ["Particles & Fields", "Gravitation, Cosmology & Astrophysics"]
status: planned
state: 2026-12
```

**Why read it.** String theory is the best-studied candidate for a quantum theory of gravity and the source of many ideas now used elsewhere in physics: holography, dualities, branes and the counting of black-hole states. You learn the theory from the relativistic string to compactification, you see how it reproduces the entropy of a black hole by counting states, and you learn what it predicts and what it does not, including the swampland program that tries to turn it into constraints on low-energy physics.

**Milestone.** The Strominger-Vafa count (1996) of the microstates of a supersymmetric five-dimensional black hole made of D-branes, which reproduces the Bekenstein-Hawking entropy A/4G (from R6), and the swampland conjectures stated with the data that test them.

**Chapters.** Part I The string. 1 The relativistic string: what does a string sweep out? The Nambu-Goto and Polyakov actions and the classical solutions. 2 Quantization: why 26 dimensions? Light-cone and covariant quantization, the spectrum and the graviton. 3 The worldsheet as a CFT: why is the string a conformal field theory? Vertex operators, the Weyl anomaly and the critical dimension (CFT from H14). 4 Superstrings: why five theories? The RNS string, the GSO projection, type I, II and heterotic strings and anomaly cancellation (Green and Schwarz, 1984). Part II Branes and dualities. 5 D-branes: what are the end points of strings? Dirichlet branes (Polchinski, 1995), gauge theories on branes and T-duality. 6 Dualities and M-theory: are the five theories one? S-duality, U-duality and eleven-dimensional M-theory (1995). 7 Black holes from strings: can black-hole entropy be counted? Strominger-Vafa, the Cardy formula and the near-horizon geometry. Part III Strings and the world. 8 Compactification: how do six dimensions hide? Calabi-Yau manifolds, moduli and mirror symmetry. 9 String phenomenology: can strings give the Standard Model? Heterotic models, intersecting branes and F-theory grand unified models. 10 Moduli stabilization and de Sitter: does string theory have the vacuum of the observed universe? Flux compactifications, KKLT (2003) and the debate on de Sitter vacua. 11 The swampland: which effective theories cannot come from quantum gravity? The weak gravity conjecture (2007), the distance conjecture (2007), the de Sitter conjecture (2018) and the trans-Planckian censorship conjecture (2020). 12 Tests and open problems: what would count as evidence? Extra dimensions at colliders, short-range tests of gravity (R8), cosmic strings and dark energy (A14, X5).

**Experiments.** No experiment has tested string theory directly. Data that bound its models: LHC searches for extra dimensions and microscopic black holes (HEPData); short-range tests of the inverse-square law (from R8); limits on cosmic strings from pulsar timing arrays (R5) and the CMB (A11); the DESI results on dark energy (DESI DR2, arXiv:2503.14738, a preference of 2.8 to 4.2 standard deviations for evolving dark energy, depending on the supernova sample), which matter for the de Sitter conjecture. These are stated with care: none of them is a test of string theory as a whole.

**Simulations.** `levels`: the mass levels of the open bosonic string; check: a tachyon at level 0 and a massless vector at level 1 only in 26 dimensions, and the level degeneracies equal the coefficients of the partition function 1/∏(1 − qⁿ)²⁴. `hardy`: asymptotic growth of string states; check: the logarithm of the level degeneracy approaches the Hardy-Ramanujan and Cardy formula as the level grows. `svcount`: degeneracies of D1-D5-P states from the partition function of the effective string; check: the logarithm of the count approaches 2π√(Q₁Q₅N) as N grows. `tdual`: the closed-string spectrum on a circle; check: the spectrum is invariant under R → α'/R with winding and momentum exchanged. `quintessence`: a scalar field with an exponential potential in an expanding universe; check: for λ² < 3 the late-time attractor has w = −1 + λ²/3, and the program plots w(z) against the w₀wₐ region of DESI DR2.

**Recent research.** The swampland program, which began with Vafa (2005), grew after the de Sitter conjecture of 2018 into a large literature on which effective theories can be coupled to gravity; the trans-Planckian censorship conjecture (2020) and the emergent string conjecture sharpened it. The status of de Sitter vacua in string theory is disputed. Hints of evolving dark energy in DESI data (2025) were read by several groups as support for quintessence of the kind the de Sitter conjecture prefers; the evidence is below five standard deviations in 2026. F-theory grand unified models remain an active route to particle physics from strings. Ideas from string theory, such as holography (X2) and the black-hole microstate counting, are used across physics even though no experiment has tested the theory.

**Sources.** Polchinski, *String Theory*, volumes I and II (1998); Zwiebach, *A First Course in String Theory* (2nd edition, 2009); Becker, Becker and Schwarz, *String Theory and M-Theory* (2007); Ibáñez and Uranga, *String Theory and Particle Physics* (2012).

**Lean.** Partial support for model building. Physlib has F-theory SU(5) grand unified models (`Physlib/StringTheory/FTheory/SU5`): the U(1) charges of the matter curves, the anomaly-free and viable charge assignments, the fluxes with no exotic matter and the chiral indices. With the charge spectra of `Physlib/Particles/SuperSymmetry/SU5`, these let a Lean box check the conditions of chapter 9 for a given model. The worldsheet theory, Calabi-Yau geometry and the swampland conjectures have no formal support and get a written reason.

**Links.** Uses math3:G15 Complex Geometry, math3:G8 Riemannian Geometry and math3:N5 Complex Analysis; math3:X5 Mirror Symmetry and math3:G38 Enumerative Geometry give the mathematics of chapter 8. Opens X1 Quantum Gravity and X2 Holography.

### H18 Nuclear Structure and Exotic Nuclei

```yaml
code: H18
title: Nuclear Structure and Exotic Nuclei
slug: nuclear-structure-and-exotic-nuclei
shelf: H
level: research
prereqs: [H5]
math3: []
pages: 380
physh: ["Nuclear Physics"]
status: planned
state: 2026-12
```

**Why read it.** More than 3,000 nuclides are known, and theory predicts thousands more that are bound but not yet made. You learn how rare-isotope beam facilities make nuclei far from stability, why magic numbers change for neutron-rich nuclei, where the drip lines lie, and how first-principles theory now predicts these limits with error bars.

**Milestone.** The limits of nuclear existence: the neutron drip line measured up to neon (Ahn and others, RIKEN, Physical Review Letters, 2019), the observation that oxygen-28 is unbound (Kondo and others, Nature, 2023), and the comparison of both with ab initio predictions and with the estimate of about 7,000 bound nuclides (Erler and others, Nature, 2012).

**Chapters.** 1 The nuclear chart: how many nuclei can exist? The landscape, the drip lines, and the history of isotope discovery. 2 Making exotic nuclei: how do you study a nucleus that lives a millisecond? Isotope separation on line, projectile fragmentation, FRIB, RIKEN RIBF, ISOLDE and FAIR. 3 Shell evolution: do magic numbers change? Islands of inversion, the tensor force, and the new magic numbers N = 32 and N = 34 (calcium-54, Nature, 2013). 4 Halos and clusters: can a nucleus have a neutron cloud? Lithium-11 (Tanihata, 1985), Borromean nuclei and the Hoyle state of carbon-12. 5 Beyond the drip lines: what is an unbound nucleus? Resonances, two-neutron decay, oxygen-28 and the tetraneutron claim (Nature, 2022). 6 The ab initio frontier: how far can first-principles theory reach? Chiral forces, coupled cluster, IMSRG, lattice EFT and their error bars. 7 Neutron skins and the equation of state: how thick is the neutron skin of lead? PREX-II and CREX, the symmetry energy, and the link to neutron stars (TOV and the mass-radius relation recalled from A16). 8 Superheavy elements: is there an island of stability? Synthesis of elements up to oganesson (118) and the search for element 120. 9 Nuclear shapes: how are deformations measured? Coulomb excitation, laser spectroscopy of charge radii, and shapes from collisions (H13). 10 Isomers and the thorium-229 nucleus: how low can a nuclear excitation be? The isomer near 8.4 eV, its nuclear structure and its laser excitation (the clock is in Q12). 11 Nuclear data for the r-process: which nuclei make gold? Masses, half-lives and fission yields of neutron-rich nuclei (the process is in A18).

**Experiments.** Real data: AME2020 and NUBASE2020; ENSDF and XUNDL; the drip-line results of RIKEN (2019) and the oxygen-28 result (2023); FRIB results since 2022; charge radii from collinear laser spectroscopy at ISOLDE and elsewhere; PREX-II (2021) and CREX (2022) parity-violating electron scattering at Jefferson Lab; the laser excitation of thorium-229 (Tiedau and others, PRL 132, 182501, 2024; Zhang and others, Nature 633, 63, 2024).

**Simulations.** `driplines`: drip lines from a liquid-drop mass model with shell corrections and from a Skyrme functional; check: the predicted last bound isotopes of oxygen to neon against AME2020 and the RIKEN result. `halo`: the wave function of a weakly bound s-wave neutron; check: the mean-square radius grows as 1/(binding energy) as the binding goes to zero. `richardson`: the exact Richardson solution of the pairing model against coupled-cluster doubles; check: CCD agrees with the exact energy at weak pairing and fails at strong pairing as the literature shows. `imsrg0`: a toy IMSRG flow for a pairing Hamiltonian; check: the flowed ground-state energy agrees with exact diagonalization. `skin`: neutron skins from a family of Skyrme functionals; check: the correlation between the skin of lead-208 and the slope of the symmetry energy, and the PREX-II and CREX values plotted on it. `uq`: Bayesian truncation errors for a chiral expansion; check: on toy series the stated credible intervals cover the truth at the stated rate.

**Recent research.** FRIB began operation in 2022 and has produced new isotopes. RIKEN fixed the neutron drip line of fluorine and neon in 2019. Oxygen-28, a doubly magic candidate, was found unbound in 2023. A tetraneutron signal was reported in 2022 and is debated. Ab initio theory reached lead-208 (2022) and now quotes error bars. The neutron skins of lead-208 (PREX-II) and calcium-48 (CREX) are hard to fit together. The thorium-229 isomer was excited by laser in 2024, and clocks based on it were reported in 2026 (Q12). The search for elements 119 and 120 is under way at RIKEN, Dubna and Berkeley.

**Sources.** Casten, *Nuclear Structure from a Simple Perspective* (2nd edition, 2000); Hergert, *A Guided Tour of ab initio Nuclear Many-Body Theory* (Frontiers in Physics, 2020); Thoennessen, *The Discovery of Isotopes* (2016).

**Lean.** Little support; Physlib has no nuclear folder. Lean boxes check the algebra of the Richardson equations for two pairs and the units of each mass formula with `Physlib/Units`. Many-body methods and their convergence get a written reason.

**Links.** Uses math3:N12 Spectral Theory, math3:P7 Mathematical Statistics and math3:C13 Monte Carlo Methods. Opens no other volume; it connects to A16 Compact Objects and High-Energy Astrophysics, A18 Nuclear Astrophysics and Q12 Quantum Metrology, Sensing and Clocks.

### H19 Precision Tests of the Standard Model

```yaml
code: H19
title: Precision Tests of the Standard Model
slug: precision-tests-of-the-standard-model
shelf: H
level: research
prereqs: [H9, Q12, H5]
math3: []
pages: 380
physh: ["Particles & Fields", "Atomic, Molecular & Optical", "Nuclear Physics"]
status: planned
state: 2026-12
```

**Why read it.** A tabletop experiment that measures a magnetic moment to a part in ten billion can see new particles too heavy for any collider. You learn how the most precise tests of the Standard Model work, from the muon g-2 to electric dipole moments, the neutron lifetime and antihydrogen, and how a puzzle is resolved when theory and experiment disagree.

**Milestone.** The muon anomalous magnetic moment: the final Fermilab result (3 June 2025), a_μ = 116 592 070.5(14.8) × 10⁻¹¹ at 127 parts per billion (world average 124 parts per billion), against the 2025 White Paper prediction 116 592 033(62) × 10⁻¹¹, which uses lattice QCD for the hadronic vacuum polarization and agrees with experiment within about 0.6 standard deviations; and the open conflict with the data-driven prediction from e⁺e⁻ data.

**Chapters.** 1 Precision as discovery: how can low energy see high energy? Loops, dimension-six operators (H7) and the reach of a measurement. 2 The electron g-2 and α: how precisely is QED tested? The Penning-trap measurement (2023), the QED series and the caesium and rubidium values of α. 3 The muon g-2 experiment: how do you measure a spin in a storage ring? The magic momentum, the field measurement and the results from Brookhaven (2006) to Fermilab (2025). 4 The muon g-2 theory: why did the prediction move? Hadronic vacuum polarization from data and from the lattice, light-by-light scattering, and the White Papers of 2020 and 2025. 5 The proton radius: why did muonic hydrogen disagree? CREMA (2010), new hydrogen spectroscopy and PRad (2019). 6 Electric dipole moments: why does no particle have one yet? The electron (JILA, 2023: |d_e| < 4.1 × 10⁻³⁰ e cm), the neutron (PSI, 2020) and atoms, and the reach into CP violation (H9, H12). 7 The neutron lifetime: why do bottles and beams disagree? UCNτ (877.75 s) against the NIST beam method (887.7 s), a gap of about 10 s at about 5 standard deviations, J-PARC (877.2 s), and the dark decay hypothesis (Fornal and Grinstein, 2018). 8 CKM unitarity: is the first row complete? V_ud from superallowed decays (H5) and neutron decay, V_us from kaons, and the Cabibbo angle anomaly. 9 Parity violation at low energy: what does the weak charge of the proton say? Atomic parity violation in caesium, Qweak (Nature, 2018) and MOLLER. 10 Antimatter: does antimatter fall and shine like matter? Antihydrogen spectroscopy (ALPHA), the antiproton charge-to-mass ratio (BASE, 2022) and the free fall of antihydrogen (ALPHA-g, 2023). 11 Clocks and constants: do the constants of nature change? Atomic and nuclear clocks as probes of new physics (clocks themselves in Q12). 12 The next decade: what will precision tell us? MUonE, the J-PARC g-2, n2EDM, new electron EDM experiments and BL3.

**Experiments.** Real data: the Fermilab Muon g-2 final result (arXiv:2506.03069; Physical Review Letters 135, 101802, 2025); the 2025 White Paper (arXiv:2505.21476; Physics Reports 1143, 2025); the electron g-2 (Fan and others, 2023); the α measurements of Parker and others (2018) and Morel and others (2020); CREMA (Nature, 2010) and PRad (Nature, 2019); the JILA electron EDM (Science, 2023); the PSI neutron EDM (2020); UCNτ, the NIST beam experiment and J-PARC for the neutron lifetime; Qweak (Nature, 2018); ALPHA, BASE (Nature, 2022) and ALPHA-g (Nature, 2023) at CERN's antimatter factory. Historic data: the CERN muon storage rings (1960s and 1970s) and Brookhaven E821 (2006).

**Simulations.** `g2ring`: spin and momentum precession in a storage ring with electric and magnetic fields; check: at the magic momentum (about 3.094 GeV/c) the electric-field term vanishes, and the anomalous precession frequency is a_μ eB/m. `qedseries`: the QED series for the electron anomaly with the published coefficients; check: the predicted a_e with the caesium and with the rubidium value of α, and the difference between the two against the measured a_e. `hvp`: the dispersion integral of the leading hadronic vacuum polarization from a public compilation of e⁺e⁻ data; check: a result near the published data-driven value of about 693 × 10⁻¹⁰ when the same data are used, and a visible shift when CMD-3 data replace the older pion data. `protonradius`: the Lamb shift of muonic hydrogen as a function of the proton radius; check: the radius of about 0.84 fm from the published CREMA transition. `lifetime`: a Monte Carlo of bottle and beam lifetime experiments with a hypothetical invisible decay branch; check: a 1% branch makes the beam lifetime about 9 s longer than the bottle lifetime. `edm`: Ramsey spin precession with electric field reversal and noise; check: the statistical sensitivity scales as 1/(Eτ√N).

**Recent research.** The muon g-2 puzzle changed between 2020 and 2025: the measurement reached 127 ppb in 2025, and the 2025 White Paper moved the prediction to lattice QCD, with which the measurement agrees; the cause of the disagreement between CMD-3 and older e⁺e⁻ data, and between those data and the lattice, is open, and MUonE at CERN aims to measure the hadronic vacuum polarization in a new way. The electron g-2 is limited by the 5-standard-deviation disagreement between the caesium and rubidium values of α. The proton radius puzzle is mostly resolved in favour of the smaller radius. The neutron lifetime puzzle is unresolved; BL3 at Oak Ridge aims to test the beam method. ALPHA-g showed in 2023 that antihydrogen falls down. Electron EDM limits keep improving with molecular ions and molecules, with limits that reach new physics at scales of tens of TeV in simple models.

**Sources.** Jegerlehner, *The Anomalous Magnetic Moment of the Muon* (2nd edition, 2017); Safronova and others, *Search for New Physics with Atoms and Molecules* (Reviews of Modern Physics, 2018); Aliberti and others, *The Anomalous Magnetic Moment of the Muon in the Standard Model: An Update* (Physics Reports, 2025).

**Lean.** Little support. Physlib has the hydrogen atom (`Physlib/QuantumMechanics/Hydrogen`) and units with dimensions (`Physlib/Units`). Lean boxes check the Thomas-BMT precession formula at the magic momentum as algebra, the units of each result and the first QED coefficient (1/2 in units of α/π). Dispersion integrals, lattice QCD and the experiments get a written reason.

**Links.** Uses math3:P7 Mathematical Statistics and math3:N23 Special Functions, Asymptotics and Approximation. Opens no other volume; it connects to X5 The Dark Sector across Physics and X9 Open Problems of Physics in 2026.

## Coverage

The `physh` fields of shelf H cover eight APS PhySH disciplines. The table gives the volumes at each level; coverage.md has the full table across all shelves.

| PhySH discipline | Undergraduate | Graduate | Research |
| --- | --- | --- | --- |
| Particles & Fields | H1 | H2, H3, H4, H6 | H7, H8, H9, H10, H11, H12, H14, H15, H16, H17, H19 |
| Nuclear Physics | H1 | H5, H6 | H7, H8, H10, H13, H18, H19 |
| Accelerators & Beams | | | H11, H13 |
| Statistical Physics & Thermodynamics | | H3 | H14 |
| Gravitation, Cosmology & Astrophysics | | | H12, H15, H17 |
| Fluid Dynamics | | | H13 |
| Condensed Matter, Materials & Applied Physics | | | H16 |
| Atomic, Molecular & Optical | | | H19 |

Particles & Fields and Nuclear Physics have their main homes here. Each has an undergraduate volume (H1), graduate volumes and research volumes. Accelerators & Beams has its graduate home on shelf E (E5, E9); H11 and H13 give it the research home that coverage.md expects, because the LHC, its high-luminosity upgrade, the future colliders and the heavy-ion runs are beam programmes as well as physics programmes. E proposes a separate research volume on beam physics (E14); that proposal does not change the `physh` fields here. Statistical Physics & Thermodynamics enters through the renormalization group (H3) and conformal field theory at critical points (H14). Gravitation, Cosmology & Astrophysics enters through dark matter and inflation in H12, gravitational dynamics from amplitudes in H15 and string theory in H17. Fluid Dynamics enters through the hydrodynamics of the quark-gluon plasma in H13. Condensed Matter, Materials & Applied Physics enters through dualities and generalized symmetries in H16, which apply to phases of matter. Atomic, Molecular & Optical enters through the precision experiments of H19: electron g-2, the fine-structure constant, the proton radius and atomic EDM searches.

## Concept homes

Each concept below has its home on shelf H; other volumes recall it and link here. Concepts used here but homed elsewhere are linked, not re-homed: the Compton effect (Q1), tunnelling (Q2), the Dirac equation (Q3), the Lamb shift measurement (Q4), computational methods (F5), Monte Carlo and statistics (F6), radiation detectors as instruments (F8), the Lorentz and Poincaré groups and Wigner's classification (F9), the Ising model (T2), the Wilson renormalization group and the conformal bootstrap as a tool for critical exponents (T4), Cherenkov radiation (E5), beam physics (E9), four-vectors and invariant mass (R1), Hawking radiation and black hole entropy (R6), short-range tests of gravity (R8), the solar neutrino problem (A2), baryogenesis and big-bang nucleosynthesis (A10), dark matter detection and axion haloscopes (A13), dark energy and the Hubble tension (A14), neutron stars (A16), the r-process and stellar reaction rates (A18), optical and nuclear clocks (Q12), the sign problem in general (C14), topological phases (C10) and the derivation of η/s = 1/4π in holography (X2).

| Concept, law, effect or experiment | Home |
| --- | --- |
| Nuclear binding energy, semi-empirical mass formula | H1 |
| Alpha decay and the Geiger-Nuttall law | H1 (tunnelling: Q2) |
| Nuclear shell model, magic numbers (first treatment) | H1 (configuration mixing: H5) |
| Quark model, hadron multiplets, colour | H1 |
| Z line shape and the number of light neutrinos | H1 (electroweak fit: H4) |
| Canonical quantization of fields, Fock space | H2 |
| Weyl, Dirac and Majorana fields; spin-statistics and CPT theorems | H2 (Dirac equation as a wave equation: Q3) |
| LSZ reduction, Wick's theorem, Feynman rules | H2 |
| Path integral for fields | H2 |
| Klein-Nishina formula | H2 (Compton effect: Q1) |
| Schwinger's α/2π, running of α | H2 |
| Yang-Mills theory, Faddeev-Popov ghosts, BRST symmetry | H3 |
| Goldstone theorem and the Higgs mechanism | H3 (broken symmetry in matter: C2) |
| Renormalization, beta functions, asymptotic freedom | H3 (Wilson renormalization group: T4) |
| Chiral anomaly, π⁰ → γγ, anomaly cancellation | H3 |
| Instantons, θ vacuum, strong CP problem | H3 (axion solution: H12) |
| Wilson lattice gauge action | H3 (lattice practice: H10) |
| Yang-Mills mass gap problem | H3 |
| Electroweak theory, W and Z bosons | H4 |
| CKM matrix, GIM mechanism | H4 (CP violation programme: H9) |
| Electroweak precision fit, W mass | H4 |
| Parton model (first treatment) | H4 (DGLAP evolution: H10) |
| Nucleon-nucleon force | H5 |
| Collective models, pairing | H5 |
| Fermi and Gamow-Teller beta decay, superallowed transitions | H5 |
| Nuclear matrix elements for 0νββ | H5 (neutrino side: H8) |
| Nuclear reactions, optical model, R-matrix | H5 (stellar rates: A18) |
| Bethe-Bloch energy loss, showers, calorimetry | H6 (detectors as instruments: F8) |
| Track fitting with the Kalman filter, anti-kT jets, particle flow, triggers | H6 |
| The 5σ discovery convention in practice | H6 (statistics: F6) |
| Matching and power counting | H7 |
| Chiral perturbation theory | H7 |
| HQET, NRQCD, SCET; toponium | H7 |
| SMEFT, Warsaw basis, positivity bounds | H7 |
| Neutrino oscillations, MSW effect, PMNS matrix | H8 (solar neutrino problem: A2) |
| Absolute neutrino mass: KATRIN and 0νββ | H8 |
| Coherent elastic neutrino-nucleus scattering as neutrino physics | H8 (as a dark matter background: A13) |
| Sterile neutrino anomalies | H8 |
| CP violation in K and B mesons, unitarity triangle | H9 |
| Rare decays, lepton flavour universality, charged lepton flavour violation | H9 |
| CP violation in baryons | H9 |
| Lattice QCD practice | H10 (Monte Carlo methods: F6) |
| DGLAP evolution, parton distribution functions | H10 |
| Exotic hadrons: tetraquarks, pentaquarks | H10 |
| QCD crossover and equation of state | H10 |
| Lattice hadronic vacuum polarization | H10 (muon g-2: H19) |
| Higgs boson properties, self-coupling, vacuum stability | H11 |
| Future colliders, physics case | H11 (machines: E9) |
| Grand unification, proton decay | H12 |
| Supersymmetry phenomenology | H12 (supersymmetric field theory: H16) |
| Peccei-Quinn mechanism, QCD axion | H12 (haloscopes: A13) |
| Leptogenesis | H12 (baryogenesis in general: A10) |
| The X17 anomaly | H12 |
| Glauber model, collective flow, jet quenching | H13 |
| η/s from heavy-ion data | H13 (holographic value: X2) |
| Quarkonium suppression | H13 |
| Virasoro algebra, minimal models, modular invariance, c-theorem | H14 |
| Conformal bootstrap as a method | H14 (critical exponents from it: T4) |
| Spinor-helicity variables, BCFW recursion, Parke-Taylor formula | H15 |
| Double copy, amplituhedron | H15 |
| Post-Minkowskian dynamics from amplitudes | H15 (waveforms: R5) |
| Supersymmetry algebra, Witten index, Seiberg-Witten theory | H16 |
| Seiberg duality, S-duality, the duality web | H16 |
| Higher-form and non-invertible symmetries, SymTFT | H16 |
| Worldsheet theory, D-branes, compactification, string dualities | H17 |
| Strominger-Vafa microstate counting | H17 (black hole entropy: R6) |
| Swampland conjectures | H17 |
| Drip lines, halo nuclei, shell evolution | H18 |
| Ab initio nuclear structure | H18 (first treatment: H5) |
| Neutron skins and the symmetry energy | H18 (neutron stars: A16) |
| Superheavy elements | H18 |
| Th-229 isomer structure | H18 (nuclear clock: Q12) |
| Muon and electron g-2 | H19 |
| Fine-structure constant tension (caesium and rubidium) | H19 |
| Proton radius puzzle | H19 (Lamb shift measurement: Q4) |
| Electric dipole moment searches | H19 |
| Neutron lifetime puzzle | H19 |
| Cabibbo angle anomaly | H19 |
| Antimatter tests of CPT and gravity | H19 |

## Proposed changes

Applied to the catalogue on 2026-12-17: items 1 to 4. E14 now also gives Accelerators & Beams a research home. The other items need no change.

1. **math3 prerequisites for shelf H.** All 19 volumes have `math3: []`, but the Links paragraphs name the mathematics that each volume uses. Proposal: give the graduate and research volumes the math3 volumes that they cannot do without: H2 [A9, G12], H3 [G12, G11], H14 [X15], H15 [A30], H16 [X7, F25], H17 [X5]. The other math3 volumes in the Links paragraphs (A1, N5, P7, C13, N12, N23) are tools that the reader can take from the volume itself, so they stay as links. The level rule must be checked for each addition with `catalogue.py check` before the change.
2. **E9 as a prerequisite of H11.** H11 gives the Higgs programme together with the HL-LHC, FCC-ee and CEPC, and it uses beam physics (luminosity, beam-beam effects, synchrotron radiation budgets) from E9. E9 is not in the closure of [H4, H6]. Proposal: H11 prereqs [H4, H6, E9]. E9 is graduate, so the level rule holds. This change and the "Accelerators & Beams" field in H11 and H13 answer proposal 1 of shelf E: the discipline keeps a research home on shelf H whether or not E14 is added.
3. **F8 as a prerequisite of H6.** H6 starts from the detector physics of F8, the home of radiation detectors as instruments. F8 is not in the closure of [H1, F6]. Shelf F proposes the same change (its proposal 3): H6 prereqs [H1, F8] in place of [H1, F6]. F6 stays in the closure through F8, and F8 is undergraduate (year 3), so the level rule holds.
4. **H5 as a prerequisite of H19.** Chapter 8 of H19 takes V_ud from superallowed nuclear decays, and chapter 7 uses the theory of neutron decay; H5 is the home of both. H5 is not in the closure of [H9, Q12]. Proposal: H19 prereqs [H9, Q12, H5]. H5 is graduate, so the level rule holds.
5. **Th-229 split, no change.** The nuclear clock stays in Q12 and the structure of the isomer is in H18. Each volume links to the other.
6. **Bootstrap split, no change.** T4 homes the conformal bootstrap as a tool that gives critical exponents. H14 homes the method: crossing, unitarity bounds and the numerical algorithm.
7. **Neutron lifetime home, no change.** The beam-bottle puzzle has its home in H19. H5 gives the theory of the decay and A10 uses the lifetime in nucleosynthesis.
