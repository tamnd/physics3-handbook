# Shelf E: Electromagnetism, optics and plasma

Shelf E holds the physics of charges, currents, fields and light, from the first lab with a magnet and a coil to the research of December 2026 on fusion, space plasmas, nanophotonics, attosecond pulses and new accelerators. It starts in year 1 with E1 Electricity and Magnetism, which reaches Maxwell's equations from measurements that a reader makes with a phone and a few coils. Year 2 adds E2 Electronics, the bench skills of every experimental physicist, and E3 Optics, light as a wave. Year 3 brings E4 Electrodynamics, where the fields become one relativistic object and radiate. Five graduate volumes follow: E5 Classical Electrodynamics at the level of a qualifying exam, E6 Lasers and Photonics, E7 Nonlinear Optics, E8 Plasma Physics and E9 Accelerator and Beam Physics. Five research volumes end the shelf: E10 Fusion Plasma Physics, E11 Space and Astrophysical Plasmas, E12 Nanophotonics and Metamaterials, E13 Attosecond and Strong-Field Physics and E14 Advanced Accelerators and Light Sources. The shelf takes its mechanics from shelf M (M1, M2), its mathematical methods from F4 and Math 3.0 (math3:N2, math3:N8, math3:N9), and its relativity from R1. It feeds shelf Q (Q1 and Q6 need E1 and E3), shelf H (H2 needs E4), shelf A (A4, A5 and A19 need E3, E4 and E11), shelf B (B2, B4 and B5) and shelf X (X8 needs E12). The Lean parts tie to Mathlib and to Physlib (formerly PhysLean; github.com/leanprover-community/physlib, on Lean v4.36.0), whose folders `Physlib/Electromagnetism`, `Physlib/Optics`, `Physlib/Relativity` and `Physlib/Units` this shelf uses.

## Summary

| Code | Title | Level | Year | Pages | Milestone |
| --- | --- | --- | --- | --- | --- |
| E1 | Electricity and Magnetism | undergraduate | 1 | 460 | Maxwell's equations from measured fields, and light as their wave |
| E2 | Electronics | undergraduate | 2 | 360 | A lock-in amplifier built and used to measure Boltzmann's constant from Johnson noise |
| E3 | Optics | undergraduate | 2 | 420 | Fraunhofer diffraction as a Fourier transform, checked on a home spectrometer |
| E4 | Electrodynamics | undergraduate | 3 | 480 | Radiation from accelerated charges: Larmor's formula and the dipole antenna |
| E5 | Classical Electrodynamics | graduate | | 550 | Green's functions of the wave equation, synchrotron radiation and radiation reaction |
| E6 | Lasers and Photonics | graduate | | 450 | The laser threshold and linewidth from rate equations, and the optical frequency comb |
| E7 | Nonlinear Optics | graduate | | 400 | Phase-matched frequency conversion and the soliton microcomb |
| E8 | Plasma Physics | graduate | | 460 | Landau damping from the Vlasov equation, and ideal MHD equilibrium |
| E9 | Accelerator and Beam Physics | graduate | | 400 | Beam emittance and luminosity, and the gain of a free-electron laser |
| E10 | Fusion Plasma Physics | research | | 420 | The Lawson criterion met: NIF ignition and the path of magnetic confinement |
| E11 | Space and Astrophysical Plasmas | research | | 400 | The solar wind and magnetic reconnection, measured in space |
| E12 | Nanophotonics and Metamaterials | research | | 400 | Light confined below the wavelength: plasmons, photonic band gaps and metasurfaces |
| E13 | Attosecond and Strong-Field Physics | research | | 380 | The three-step model of high harmonics and the measurement of attosecond pulses |
| E14 | Advanced Accelerators and Light Sources | research | | 380 | The energy gain of a plasma wakefield accelerator from its scaling laws |

Totals: 14 volumes, 5,960 pages. Undergraduate: 4 volumes, 1,720 pages (year 1: 1 volume, 460 pages; year 2: 2 volumes, 780 pages; year 3: 1 volume, 480 pages). Graduate: 5 volumes, 2,260 pages. Research: 5 volumes, 1,980 pages.

## Undergraduate

### E1 Electricity and Magnetism

```yaml
code: E1
title: Electricity and Magnetism
slug: electricity-and-magnetism
shelf: E
level: undergraduate
year: 1
prereqs: [M1]
math3: [math3:N2]
pages: 460
physh: ["General Physics"]
status: planned
```

**Why read it.** Every motor, phone and power line works by the laws of this volume, and the same laws predict light. You learn the four field equations of Maxwell from experiments that you do yourself, and at the end you can compute the speed of light from two constants that you measured on a desk.

**Milestone.** Maxwell's equations in integral and differential form, each one tested by a home measurement, and the wave equation that follows from them with speed 1/√(ε₀μ₀) = c.

**Chapters.** Part I Electrostatics. 1 Charge: why does a rubbed balloon stick to a wall? Charge is conserved and quantized (Millikan's data), and Coulomb's law gives the force. 2 The electric field: how can a force act across empty space? Field lines, superposition and the field of continuous charges. 3 Gauss's law: why is the field of a charged sphere the same as that of a point? Flux and the divergence theorem (math3:N2) give the integral and differential forms. 4 Potential and energy: what does a battery's "1.5 V" measure? Potential, equipotentials, the energy of a field. 5 Conductors, capacitors and dielectrics: why does a capacitor store energy? Boundary conditions, capacitance, polarization and the dielectric constant. Part II Currents and magnetism. 6 Current and resistance: what moves in a wire, and how fast? Drift velocity, Ohm's law, RC circuits. 7 The magnetic field: why does a compass needle turn near a wire (Oersted)? The Lorentz force, the motion of charges, the Hall effect. 8 Sources of the field: how does a current make a field? Biot-Savart and Ampère's law, solenoids and coils. 9 Magnetism in matter: why is iron magnetic and copper not? Dia-, para- and ferromagnetism, hysteresis. Part III Induction and waves. 10 Faraday's law: why does a magnet slow down in a copper pipe? Induction, Lenz's law, generators, transformers. 11 Inductance and AC circuits: why does a coil resist change? LR and LC circuits, resonance, impedance with complex numbers. 12 Maxwell's equations: why must a changing electric field make a magnetic field? The displacement current closes the set. 13 Electromagnetic waves: what is light? The wave equation, c from ε₀ and μ₀, energy and momentum of the wave.

**Experiments.** Home labs: a balloon and a soda can electroscope; the field of a coil mapped with the magnetometer of a phone (phyphox) and compared with Biot-Savart; Earth's magnetic field and its dip angle with the same phone; an RC discharge recorded with an Arduino analog input and fitted to an exponential; a magnet dropped through a copper pipe and an aluminium pipe, timed with phyphox acoustic stopwatch, to measure eddy-current damping; a transformer from two coils on a nail with a function generator app; the Hall effect with a cheap Hall sensor module; ε₀ from a parallel-plate capacitor of kitchen foil measured with a multimeter, and μ₀ from the force between two coils on a kitchen scale, so that the reader computes c. Historic data: Millikan's oil-drop data (1913) analysed for charge quantization; Coulomb's torsion balance; Weber and Kohlrausch's 1856 measurement of the ratio of units that gave a speed near c. Reference values from NIST CODATA.

**Simulations.** `fieldlines`: draws the field lines and equipotentials of point charges; check: the flux through a closed curve equals the enclosed charge to 10⁻⁶. `laplace2d`: solves Laplace's equation by relaxation for a capacitor of any shape; check: capacitance of a parallel plate against the formula in the limit of large plates. `biotsavart`: integrates the field of a coil of any shape; check: the field on the axis of a loop and of a long solenoid. `rlc`: integrates RLC circuits; check: resonance frequency and quality factor against the analytic values. `maxwell1d`: a finite-difference time-domain (FDTD) solver in one dimension; check: the pulse speed equals 1/√(ε₀μ₀) and energy is conserved in a lossless run.

**Sources.** Purcell and Morin, *Electricity and Magnetism* (3rd edition, 2013); Griffiths, *Introduction to Electrodynamics* (4th edition, 2013); Feynman, Leighton and Sands, *The Feynman Lectures on Physics*, volume II (1964).

**Lean.** Mathlib has the vector calculus that the volume uses in coordinates: derivatives in ℝ^n, the divergence theorem on boxes (`Mathlib/MeasureTheory/Integral/DivergenceTheorem.lean`) and interval integrals. Lean boxes check the algebra of the field of a ring and of a solenoid, the solution of the RC and LC equations, and the step from Maxwell's equations to the wave equation in one dimension. Physlib has an electromagnetism folder with the vacuum equations and plane waves (`Physlib/Electromagnetism/Vacuum`), which the last chapter can cite. Units of every displayed equation are checked with the units layer of ../43-lean.md. Stokes' theorem on surfaces in ℝ^3 is not yet in Mathlib in the form the volume needs, so the integral forms of Faraday's and Ampère's laws get a written reason.

**Links.** Uses math3:N2, and M1 for forces and energy. Opens E2 Electronics, E3 Optics, Q1 Modern Physics, R1 Special Relativity and B2 Energy and Environmental Physics.

### E2 Electronics

```yaml
code: E2
title: Electronics
slug: electronics
shelf: E
level: undergraduate
year: 2
prereqs: [E1]
math3: []
pages: 360
physh: ["General Physics", "Condensed Matter, Materials & Applied Physics"]
status: planned
```

**Why read it.** Every measurement in modern physics ends as a voltage in a circuit. This volume teaches you to build, test and trust the circuits between a sensor and a computer, and to see the noise that sets the limit of every measurement.

**Milestone.** A home-built lock-in amplifier that pulls a signal out of noise a hundred times larger, and a measurement of Boltzmann's constant from the Johnson noise of a resistor, within 10 percent of the CODATA value.

**Chapters.** 1 Circuits as models: why does a real battery sag under load? Thévenin and Norton, linear networks, the multimeter and its limits. 2 Signals in time and frequency: why does a speaker cable not matter but an antenna cable does? Phasors, impedance, filters and Bode plots. 3 Diodes: how does a phone charger turn AC into DC? The pn junction as a device (physics in C5), rectifiers, LEDs and photodiodes. 4 Transistors: how does a small current control a large one? Bipolar and field-effect transistors as switches and amplifiers. 5 Operational amplifiers: how can one chip do almost any analog task? Feedback, the golden rules, amplifiers, integrators, active filters. 6 Feedback and stability: why does a microphone near a speaker howl? Loop gain, phase margin, oscillators. 7 Noise: what is the smallest signal you can measure? Johnson, shot and 1/f noise, noise figure. 8 Digital logic: how does a circuit count? Gates, flip-flops, timing. 9 Converting signals: how does a microcontroller hear an analog world? Sampling, the Nyquist rate, aliasing, ADC and DAC resolution. 10 Microcontrollers in the lab: how do you build an instrument? An Arduino or ESP32 with sensors, timing and data logging. 11 Lock-in detection: how do you see a signal buried in noise? Phase-sensitive detection, built and tested. 12 Transmission lines and shielding: why do fast signals reflect? Characteristic impedance, grounding, shielding.

**Experiments.** Home labs with a breadboard, a multimeter, an Arduino or ESP32, a sound card used as an oscilloscope, and a parts kit: RC and RLC filters measured against Bode plots; a diode I-V curve swept by the microcontroller, with the ideality factor fitted; a transistor amplifier and its gain; an op-amp integrator; a 555 oscillator; aliasing shown by sampling a known sine wave below the Nyquist rate; Johnson noise of resistors at room temperature and in ice water, amplified by a low-noise op-amp and read by the sound card, to estimate k_B; shot noise of a photodiode current to estimate the electron charge; a lock-in amplifier made from an ESP32 that recovers an LED signal in room light. Historic data: Johnson's 1928 and Nyquist's 1928 papers on thermal noise, re-analysed.

**Simulations.** `spice`: a small nodal-analysis circuit solver for linear networks with capacitors and inductors; check: RC step response and RLC resonance against the analytic forms. `bode`: computes transfer functions; check: the -3 dB point of RC filters. `noise`: generates Johnson and 1/f noise and estimates spectra with Welch's method; check: the flat spectrum equals 4k_BTR. `lockin`: simulates phase-sensitive detection; check: the recovered amplitude and the noise bandwidth set by the time constant. `adc`: quantization and aliasing; check: quantization noise power equals Δ²/12.

**Sources.** Horowitz and Hill, *The Art of Electronics* (3rd edition, 2015); Hayes and Horowitz, *Learning the Art of Electronics* (2016); Sedra and Smith, *Microelectronic Circuits* (7th edition, 2015).

**Lean.** Lean boxes check the algebra of the ideal op-amp configurations, the transfer function of RC and RLC filters as rational functions, and the Nyquist-Shannon statement for band-limited signals in the form Mathlib supports. Little support beyond that: device physics and noise measurement are empirical, and Mathlib has no circuit theory. Units of every displayed equation are checked.

**Links.** Uses math3:C6 Signal Processing for sampling and filters. Opens F8 Experimental Methods and Instrumentation; the device physics of the pn junction is in C5.

### E3 Optics

```yaml
code: E3
title: Optics
slug: optics
shelf: E
level: undergraduate
year: 2
prereqs: [M2, E1]
math3: []
pages: 420
physh: ["Atomic, Molecular & Optical"]
status: planned
```

**Why read it.** Light carries almost everything that you know about the universe, from a phone camera to a galaxy spectrum. This volume shows how lenses, interference and diffraction work, and you build a spectrometer and an interferometer at home that measure lengths smaller than a wavelength.

**Milestone.** Fraunhofer diffraction as the Fourier transform of the aperture, checked by measuring the diffraction patterns of a slit, a grating and a hair with a laser pointer, and used to resolve the sodium doublet on a home spectrometer.

**Chapters.** 1 What light is: how fast is it, and how do you know? The history from Rømer to Maxwell, and light as an electromagnetic wave (E1). 2 Reflection and refraction: why does a straw look bent in water? Fermat's principle, Snell's law, total internal reflection, fibres. 3 Lenses and mirrors: how does a camera form an image? Paraxial optics, ray matrices, aberrations. 4 Optical instruments: how does a telescope see farther than an eye? Magnifiers, microscopes, telescopes, resolution and the eye. 5 Polarization: why do sunglasses cut glare? Jones vectors, Malus's law, Brewster's angle, wave plates, birefringence. 6 Fresnel equations: how much light does glass reflect? Boundary conditions for waves, reflection coefficients. 7 Interference: why do soap films show colours? Two-beam interference, thin films, Michelson's interferometer. 8 Coherence: why do two candles never interfere? Temporal and spatial coherence, the coherence length. 9 Multiple-beam interference: how do you make a very sharp filter? The Fabry-Pérot interferometer and finesse. 10 Diffraction: why does light bend around an edge? Huygens-Fresnel, single slit, circular aperture and the Airy pattern. 11 Fourier optics: what does a lens compute? Fraunhofer diffraction as a Fourier transform, spatial filtering, the 4f system. 12 Gratings and spectroscopy: how do astronomers read starlight? Resolving power, the grating equation, spectra of lamps and the Sun. 13 Light in matter: why is the sky blue and a prism colourful? Dispersion, the Lorentz oscillator, absorption and scattering.

**Experiments.** Home labs: Snell's law with a laser pointer and a water tank; total internal reflection in a water jet; lens focal lengths with a phone torch; Malus's law with two polarizers, using the phone light sensor in phyphox and a laptop LCD as the first polarizer; Brewster's angle from a glass sheet; the track pitch of a CD and a DVD from their diffraction; the width of a hair by diffraction; a phone spectrometer from a DVD grating and a box, calibrated on a fluorescent lamp, used to see the sodium doublet in a street lamp or a salt flame; a Michelson interferometer from a kit or from mirrors on a heavy board, measuring the wavelength of a laser and the thermal expansion of a metal rod. Safety: class 2 laser pointers only, never into an eye. Historic data: Fizeau's 1849 speed of light; Michelson and Morley's 1887 data (analysed again in R1); Fraunhofer's lines in the solar spectrum against the NIST Atomic Spectra Database.

**Simulations.** `raytrace`: traces rays through spherical surfaces; check: the thin-lens equation in the paraxial limit and the spherical aberration of a ball lens. `jones`: polarization with Jones matrices; check: Malus's law and quarter-wave plate output. `fresnel`: reflection coefficients; check: zero p-reflection at Brewster's angle and energy conservation R + T = 1. `fraunhofer`: computes diffraction patterns with a fast Fourier transform; check: the Airy first zero at 1.22λ/D and the sinc pattern of a slit. `fabryperot`: transmission of a cavity; check: free spectral range and finesse against the Airy formula. `fdtd2d`: a two-dimensional FDTD solver; check: refraction angles against Snell's law.

**Sources.** Hecht, *Optics* (5th edition, 2017); Pedrotti, Pedrotti and Pedrotti, *Introduction to Optics* (3rd edition, 2007); Goodman, *Introduction to Fourier Optics* (3rd edition, 2005).

**Lean.** Mathlib has the Fourier transform on ℝ^n (`Mathlib/Analysis/Fourier/FourierTransform.lean`) and complex analysis, so Lean boxes check the diffraction pattern of a slit as the transform of a box function, the Jones matrix algebra, and the Fresnel coefficients at normal incidence. Physlib has an optics folder with polarization, frequency and wavelength (`Physlib/Optics`), which can state the first definitions. Ray optics and aberration theory have little support. Units of every displayed equation are checked.

**Links.** Uses math3:N8 Fourier Analysis and math3:A1 Linear Algebra. Opens E4 Electrodynamics, Q6 Quantum Optics, A4 Observational Astronomy and B5 Medical Physics.

### E4 Electrodynamics

```yaml
code: E4
title: Electrodynamics
slug: electrodynamics
shelf: E
level: undergraduate
year: 3
prereqs: [E3, F4, R1]
math3: []
pages: 480
physh: ["General Physics", "Atomic, Molecular & Optical"]
status: planned
```

**Why read it.** In E1 the fields were measured; here they become one relativistic object that carries energy and momentum and radiates. You learn to solve the boundary value problems of electrostatics, to guide waves, and to compute how an antenna or an accelerated electron radiates.

**Milestone.** The Liénard-Wiechert fields of a moving charge and Larmor's formula, with the radiation pattern of a half-wave dipole antenna computed and compared with a measurement.

**Chapters.** Part I Static fields with full methods. 1 Boundary value problems: how do you find the field near a conductor of any shape? Uniqueness, images, separation of variables in Cartesian, spherical and cylindrical coordinates (F4). 2 Multipoles: what does a distant charge distribution look like? The multipole expansion and Legendre polynomials. 3 Fields in matter: why does water screen charges? Polarization, bound charges, D and H, linear media. 4 Magnetostatics with vector potentials: why is the vector potential useful? Gauge choice and the field of a magnetized sphere. Part II Dynamics. 5 Conservation laws: where is the energy of a field? Poynting's theorem and the Maxwell stress tensor, momentum of light. 6 Waves in media: why does metal reflect and glass transmit? Waves in dielectrics and conductors, skin depth, plasma frequency. 7 Waveguides and cavities: how does a microwave oven confine its waves? TE and TM modes, cut-off, resonant cavities. 8 Potentials and gauges: why does retardation matter? Retarded potentials and Jefimenko's equations. 9 Radiation: why do accelerated charges shine? Liénard-Wiechert potentials, Larmor's formula, dipole radiation. 10 Antennas: how does a phone send a signal? The half-wave dipole, gain and arrays. 11 Scattering: why is the sky blue? Rayleigh and Thomson scattering, cross-sections. Part III Relativity. 12 Covariant electrodynamics: how do E and B change between frames? The field tensor F^μν, four-current and the covariant Maxwell equations (R1). 13 Relativistic charges: what changes at high speed? Relativistic Larmor formula and a first look at synchrotron radiation (full treatment in E5).

**Experiments.** Home labs: the speed of light from the standing wave of a microwave oven, melting a chocolate bar (with the turntable removed, with an adult); the skin depth of aluminium foil at Wi-Fi frequencies, from the received signal strength (RSSI) reported by an ESP32 behind layers of foil; the radiation pattern of a home-made half-wave dipole for a 433 MHz transmitter module, measured by rotating it and logging RSSI; Rayleigh scattering in water with a few drops of milk and a torch, with polarization seen through a polarizer; a coaxial cable as a transmission line with reflections timed by a microcontroller. Historic data: Hertz's 1888 measurements of radio waves; Rowland's 1878 convection current; the polarization of skylight. Reference: NIST CODATA for e, ε₀ and c.

**Simulations.** `images`: method of images for planes and spheres; check: the potential vanishes on the conductor to 10⁻¹². `multipole`: computes multipole moments of a charge distribution; check: the far field converges to the expansion. `waveguide`: finds TE and TM modes of rectangular guides by finite differences; check: cut-off frequencies against the analytic formula. `lienard`: computes the fields of a moving charge by retarded time root-finding; check: the Coulomb field in uniform motion against the Lorentz-boosted field, and the radiated power against Larmor. `dipole`: radiation pattern of linear antennas; check: the half-wave dipole directivity of about 1.64.

**Sources.** Griffiths, *Introduction to Electrodynamics* (4th edition, 2013); Zangwill, *Modern Electrodynamics* (2013); Purcell and Morin (3rd edition, 2013) for the relativity of fields.

**Lean.** Mathlib has Legendre polynomials and the analysis behind separation of variables only in part, so Lean boxes check the algebra of the multipole terms and the field of a uniformly moving charge as a Lorentz transform. Physlib has the Lorentz group, Minkowski metric and tensor index notation (`Physlib/Relativity`), so the covariant Maxwell equations and the transformation of the field tensor can be stated and checked. Physlib's electromagnetism folder has kinematic and dynamic parts that the covariant chapter can build on. Units of every displayed equation are checked.

**Links.** Uses math3:N9 Partial Differential Equations and math3:N23 Special Functions, Asymptotics and Approximation (through F4). Opens E5 Classical Electrodynamics, E6 Lasers and Photonics, H2 Quantum Field Theory, A5 Radiative Processes in Astrophysics and B4 Geophysics.

## Graduate

### E5 Classical Electrodynamics

```yaml
code: E5
title: Classical Electrodynamics
slug: classical-electrodynamics
shelf: E
level: graduate
prereqs: [E4]
math3: []
pages: 550
physh: ["General Physics", "Atomic, Molecular & Optical", "Accelerators & Beams"]
status: planned
state: 2026-12
```

**Why read it.** This is the electrodynamics of a qualifying exam and of a working physicist. You learn the Green's function methods that solve any linear field problem, the radiation of relativistic charges that lights up synchrotrons and pulsars, and the old puzzle of radiation reaction, which laser experiments now test.

**Milestone.** The spectrum of synchrotron radiation derived from the Liénard-Wiechert fields and compared with the measured spectrum of a light source, and the Landau-Lifshitz form of radiation reaction compared with the 2018 laser-plasma experiments.

**Chapters.** Part I Static and quasi-static fields. 1 Green's functions for Laplace's equation: how do you solve any electrostatic problem? Dirichlet and Neumann problems, eigenfunction expansions. 2 Special geometries: what happens near a sharp edge? Conformal maps, cylindrical and spherical harmonics, Bessel functions. 3 Magnetostatics and quasi-statics: how do eddy currents shield? Diffusion of fields in conductors. Part II Waves. 4 Plane waves and dispersion: why must a signal not outrun light? Kramers-Kronig relations from causality. 5 Guided waves and resonators: how much loss does a real cavity have? Q factor, coupling and perturbation of cavities. 6 Green's functions of the wave equation: what does a source radiate? Retarded and advanced solutions, the multipole expansion of radiation. 7 Scattering and diffraction: how do you compute the shadow of an object? Vector diffraction theory, Mie scattering, the optical theorem. Part III Relativistic charges. 8 The covariant theory: what is the action of the field? The Lagrangian of Maxwell theory, the stress-energy tensor, Noether currents. 9 Radiation of relativistic charges: why is a synchrotron beam a narrow cone? The angular and spectral distribution, the critical frequency. 10 Synchrotron and undulator radiation: how do light sources work? Bending magnets, wigglers, undulators (FEL gain in E9). 11 Cherenkov and transition radiation: how do particle detectors see charges? The Frank-Tamm formula and its use in detectors. 12 Bremsstrahlung and collisions: why does a fast electron lose energy in matter? Classical bremsstrahlung and energy loss. 13 Radiation reaction: does an electron feel its own field? The Abraham-Lorentz-Dirac equation, runaway solutions, the Landau-Lifshitz equation. 14 Limits of the classical theory: where does it fail? Self-energy, the classical electron radius, the step to QED (H2).

**Experiments.** Real data: synchrotron spectra and source parameters from published light-source tables and the LBNL X-ray Data Booklet; X-ray optical constants from the CXRO database (henke.lbl.gov) for scattering calculations; Mie scattering of polystyrene spheres compared with published extinction spectra; Cherenkov angles in water against the refractive index from refractiveindex.info; the 2018 radiation-reaction experiments with laser-wakefield electrons colliding with intense laser pulses (Cole et al., Physical Review X, 2018; Poder et al., Physical Review X, 2018), analysed from their published spectra. A bench experiment: Q factors of a copper cavity measured with a cheap vector network analyser (NanoVNA).

**Simulations.** `green`: solves Poisson problems with Green's functions and with a multigrid solver; check: the two agree to 10⁻⁸ on a sphere. `mie`: computes Mie coefficients; check: the Rayleigh limit and the extinction paradox (Q_ext → 2). `synchrotron`: integrates the radiation of a charge on a circle; check: the spectrum against the Bessel-function formula and the critical frequency. `cherenkov`: computes the Frank-Tamm spectrum; check: the angle cos θ = 1/(nβ). `radreact`: integrates the Landau-Lifshitz equation for an electron in a laser pulse; check: the energy loss against the classical estimate in the weak-field limit.

**Recent research.** Radiation reaction in the strong-field regime: the experiments of Cole et al. (2018) and Poder et al. (2018) saw energy loss of electrons in laser fields, and the classical and quantum descriptions are still compared. Abraham-Minkowski debate on the momentum of light in media, with experiments on radiation pressure in fluids and fibres. Optical angular momentum and structured light. The volume reaches these as model calculations; the quantum side is in H2 and E13.

**Sources.** Jackson, *Classical Electrodynamics* (3rd edition, 1999); Zangwill, *Modern Electrodynamics* (2013); Landau and Lifshitz, *The Classical Theory of Fields* (4th English edition, 1975); Schwinger, DeRaad, Milton and Tsai, *Classical Electrodynamics* (1998).

**Lean.** Mathlib has the Fourier transform, Bessel-type special functions only in part, and the Cauchy integral theory behind Kramers-Kronig; Lean boxes state the Kramers-Kronig relations for a causal response and check the algebra of the stress-energy tensor. Physlib has the Lorentz group, tensor notation and an electromagnetism folder with distributional fields (`Physlib/Electromagnetism/Distributional`), which supports the point charge as a distribution. Radiation reaction and synchrotron spectra have little support: the asymptotics of the Bessel functions are not in Mathlib. Units of every displayed equation are checked.

**Links.** Uses math3:N23 Special Functions, Asymptotics and Approximation, math3:N5 Complex Analysis, math3:C42 Electromagnetic Waves and Photonics. Opens E8 Plasma Physics and E9 Accelerator and Beam Physics.

### E6 Lasers and Photonics

```yaml
code: E6
title: Lasers and Photonics
slug: lasers-and-photonics
shelf: E
level: graduate
prereqs: [E4, Q3]
math3: []
pages: 450
physh: ["Atomic, Molecular & Optical", "Condensed Matter, Materials & Applied Physics"]
status: planned
state: 2026-12
```

**Why read it.** The laser is the tool of half of modern physics, from atomic clocks to gravitational-wave detectors. This volume explains how a laser works, how its light is guided and shaped, and how ultrashort pulses and frequency combs turned light into a ruler and a clock.

**Milestone.** The laser threshold, output power and Schawlow-Townes linewidth from the rate equations, and the optical frequency comb: how a mode-locked laser links an optical frequency to a microwave clock.

**Chapters.** 1 Light and atoms: why can light be amplified? Einstein coefficients, stimulated emission and population inversion (from Q3). 2 Gain media: what makes a good laser material? Three- and four-level systems, line shapes, gas, solid-state, fibre and semiconductor gain. 3 Optical resonators: why does a laser beam stay narrow? Stability, Gaussian beams, transverse and longitudinal modes. 4 Laser dynamics: why does a laser switch on at a threshold? Rate equations, relaxation oscillations, Q-switching. 5 Linewidth and noise: how pure can laser light be? Spontaneous emission noise, the Schawlow-Townes limit, frequency stabilization (Pound-Drever-Hall). 6 Semiconductor lasers and LEDs: how does a laser pointer work? Heterostructures, quantum wells, VCSELs. 7 Guided waves: how does light cross an ocean? Optical fibres, modes, dispersion and loss; integrated waveguides. 8 Photonic devices: how is light switched and detected? Modulators, photodetectors, silicon photonics. 9 Ultrashort pulses: how short can a pulse be? Mode locking, dispersion management, pulse measurement. 10 Amplifying pulses: how do you make a petawatt? Chirped pulse amplification. 11 Frequency combs: how do you count the oscillations of light? The comb equation, self-referencing and optical clocks (clocks in Q12). 12 Lasers as tools: what can light do to matter? Optical tweezers, cooling (pointer to Q8), interferometry for gravitational waves (pointer to R5).

**Experiments.** Real data and bench work: the spectrum and beam profile of a laser pointer measured with a phone camera and a knife edge, fitted to a Gaussian beam; the threshold curve of a laser diode measured with an Arduino current source and a photodiode; the mode spacing of a He-Ne or diode laser through a scanning Fabry-Pérot; fibre attenuation data from manufacturer datasheets; laser transitions from the NIST Atomic Spectra Database; dispersion of glasses from refractiveindex.info; published data from the 2018 Nobel Prize work on chirped pulse amplification (Strickland and Mourou, 1985) and on optical tweezers (Ashkin); the squeezed-light injection in LIGO and Virgo during O3 from the published papers (Tse et al., Physical Review Letters, 2019; Acernese et al., Physical Review Letters, 2019).

**Simulations.** `rateeq`: integrates the laser rate equations; check: threshold and slope efficiency against the analytic steady state, and the relaxation oscillation frequency. `gaussbeam`: ABCD propagation of Gaussian beams; check: the stability condition of two-mirror cavities. `fibremodes`: solves for the modes of a step-index fibre; check: the single-mode cut-off V = 2.405. `modelock`: a simple mode-locking model; check: pulse width against the gain bandwidth. `comb`: synthesizes a comb and its beat notes; check: the offset frequency recovered by f-2f self-referencing.

**Recent research.** The 2018 Nobel Prize in Physics went to Arthur Ashkin for optical tweezers and to Gérard Mourou and Donna Strickland for chirped pulse amplification. Petawatt-class laser facilities, such as the Extreme Light Infrastructure (ELI) in Europe, extend laser-plasma studies (E8, E13). Squeezed light reduced the quantum noise of LIGO and Virgo in O3 (2019). Silicon and thin-film lithium niobate photonics move lasers, modulators and detectors onto chips (nonlinear devices in E7). Frequency combs and optical clocks now reach fractional uncertainties near 10⁻¹⁸ (detail in Q12).

**Sources.** Saleh and Teich, *Fundamentals of Photonics* (3rd edition, 2019); Siegman, *Lasers* (1986); Milonni and Eberly, *Laser Physics* (2010).

**Lean.** Lean boxes check the steady states and stability of the rate equations (ODE results in Mathlib, `Mathlib/Analysis/ODE`), the ABCD matrix algebra and the cavity stability condition, and the comb equation f_n = f_ceo + n f_rep. Device physics and noise measurements have little support. Units of every displayed equation are checked.

**Links.** Uses math3:N4 Ordinary Differential Equations, math3:N8 Fourier Analysis and math3:C42 Electromagnetic Waves and Photonics. Opens E7 Nonlinear Optics; connects to Q6, Q12 and R5.

### E7 Nonlinear Optics

```yaml
code: E7
title: Nonlinear Optics
slug: nonlinear-optics
shelf: E
level: graduate
prereqs: [E6]
math3: []
pages: 400
physh: ["Atomic, Molecular & Optical", "Nonlinear Dynamics"]
status: planned
state: 2026-12
```

**Why read it.** A green laser pointer is an infrared laser with a crystal that doubles its frequency. This volume explains how intense light changes the medium it passes through, so that colours mix, pulses compress into solitons and a ring of glass on a chip makes a comb of hundreds of frequencies.

**Milestone.** Phase-matched second-harmonic generation, with the conversion efficiency computed from the coupled-wave equations, and the dissipative Kerr soliton in a microresonator from the Lugiato-Lefever equation.

**Chapters.** 1 The nonlinear susceptibility: why does strong light behave differently? The anharmonic oscillator, χ(2) and χ(3), symmetry rules. 2 Wave mixing: how do two beams make a third? The coupled-wave equations, sum and difference frequencies. 3 Phase matching: why does the crystal angle matter? Birefringent and quasi-phase matching, periodically poled crystals. 4 Parametric amplification and oscillation: how do you tune a laser over an octave? OPA and OPO, threshold and tuning. 5 The Kerr effect: how does light focus itself? Self-focusing, self-phase modulation, the critical power. 6 Pulses in fibres: how does a pulse keep its shape over a long fibre? The nonlinear Schrödinger equation and optical solitons. 7 Supercontinuum: how does one colour become white light? Soliton fission and dispersive waves. 8 Stimulated scattering: why do fibres limit power? Raman and Brillouin scattering. 9 Resonant nonlinearities: what happens near an atomic line? Saturation, electromagnetically induced transparency, slow light. 10 Microresonator combs: how does a chip make a frequency comb? The Lugiato-Lefever equation and dissipative Kerr solitons. 11 Nonlinear optics of single photons: how are entangled photons made? Spontaneous parametric down-conversion and squeezing (quantum theory in Q6). 12 Towards strong fields: when does perturbation theory fail? The breakdown of the χ(n) series and the step to E13.

**Experiments.** Real data and bench work: second-harmonic generation in a green laser pointer, with the infrared leak seen by a phone camera without an IR filter; phase-matching angles of BBO, KTP and lithium niobate computed from Sellmeier coefficients on refractiveindex.info and compared with vendor tables; published spectra of supercontinuum in photonic crystal fibre; the first soliton microcombs (Herr et al., Nature Photonics, 2014) re-analysed from published figures; spontaneous parametric down-conversion data from published quantum optics experiments.

**Simulations.** `cwe`: integrates the coupled-wave equations; check: the undepleted-pump limit and Manley-Rowe relations. `phasematch`: computes phase-matching angles from Sellmeier equations; check: published angles for type I SHG in BBO at 1064 nm. `nlse`: split-step Fourier solver for the nonlinear Schrödinger equation; check: the fundamental soliton keeps its shape and the integrals of motion are conserved. `supercontinuum`: the generalized NLSE with Raman response; check: the soliton self-frequency shift. `lle`: the Lugiato-Lefever equation; check: the soliton existence range and the comb spectrum envelope.

**Recent research.** Soliton microcombs (Herr et al., 2014) and their use in spectroscopy, ranging and optical communication. Thin-film lithium niobate devices for modulators and frequency conversion (Wang et al., Nature, 2018). Squeezed light for gravitational-wave detectors (O3, 2019). Open problems: efficient on-chip frequency conversion at the single-photon level, and power handling of integrated nonlinear devices.

**Sources.** Boyd, *Nonlinear Optics* (4th edition, 2020); Agrawal, *Nonlinear Fiber Optics* (6th edition, 2019); Shen, *The Principles of Nonlinear Optics* (1984); Kippenberg, Gaeta, Lipson and Gorodetsky, "Dissipative Kerr solitons in optical microresonators" (Science, 2018).

**Lean.** Lean boxes check the Manley-Rowe relations from the coupled-wave equations, the conserved quantities of the nonlinear Schrödinger equation for smooth solutions, and the sech soliton as an exact solution. Mathlib has ODE theory but little on dispersive PDE, so well-posedness of the NLSE gets a written reason and a link to math3:N18. Units of every displayed equation are checked.

**Links.** Uses math3:N18 Nonlinear Dispersive and Wave Equations and math3:N4 Ordinary Differential Equations. Opens E12 Nanophotonics and Metamaterials and E13 Attosecond and Strong-Field Physics; connects to M10 Nonlinear Waves and Solitons and Q6.

### E8 Plasma Physics

```yaml
code: E8
title: Plasma Physics
slug: plasma-physics
shelf: E
level: graduate
prereqs: [E5, T3]
math3: []
pages: 460
physh: ["Plasma Physics"]
status: planned
state: 2026-12
```

**Why read it.** Almost all visible matter in the universe is plasma: the Sun, the solar wind, lightning and the inside of a fusion reactor. This volume gives the three descriptions of a plasma (single particles, kinetic theory and fluids), and shows when each one holds.

**Milestone.** Landau damping derived from the linearized Vlasov equation and checked against a simulation and published measurements, and the ideal MHD equilibrium of a cylindrical pinch with its first instabilities.

**Chapters.** Part I Basic ideas. 1 What a plasma is: when does an ionized gas act collectively? Debye shielding, the plasma parameter, plasma frequency. 2 Single particles: how does a charge move in a magnetic field? Gyration, drifts, magnetic mirrors, adiabatic invariants. 3 Collisions: why does a hot plasma conduct so well? Coulomb collisions, Spitzer resistivity. Part II Fluids. 4 Two-fluid equations: how do electrons and ions move together? Moments of the kinetic equation (from T3). 5 Waves in a cold plasma: why does the ionosphere reflect radio waves? Electron and ion waves, the dispersion relation, cut-offs and resonances. 6 Magnetohydrodynamics: when does a plasma act like a conducting fluid? Frozen-in flux, Alfvén waves, magnetic pressure. 7 Equilibrium and stability: how do you hold a plasma in a magnetic field? Pinches, the energy principle, kink and sausage modes. Part III Kinetic theory. 8 The Vlasov equation: what happens when collisions are rare? Collisionless dynamics and its invariants. 9 Landau damping: why do waves decay without collisions? The Landau contour and the physics of resonant particles. 10 Kinetic instabilities: why do beams make waves? Two-stream and bump-on-tail instabilities, quasilinear theory. 11 Waves in hot magnetized plasmas: how do you heat a plasma with radio waves? Cyclotron resonance and Bernstein waves. 12 Sheaths and probes: what does a probe in a plasma measure? The Bohm criterion and Langmuir probes. 13 Nonlinear plasma physics: what happens at large amplitude? Solitons, shocks, ponderomotive force, wakefields (accelerators in E9, fusion in E10, space in E11).

**Experiments.** Bench and real data: a glow discharge in a fluorescent tube studied with a home-made Langmuir probe (mains and high voltage only with an experienced supervisor; a safety box in the text); Paschen's law from published breakdown data; ionosonde data on electron density from the Global Ionospheric Radio Observatory (GIRO); solar wind density, temperature and field from NASA OMNIWeb, used to compute the plasma parameter and the Alfvén speed; Alfvén waves and other results from the Large Plasma Device (LAPD) at UCLA, from published data; the NRL Plasma Formulary as the reference for numbers.

**Simulations.** `orbits`: integrates charged particle orbits with the Boris pusher; check: the drift velocities against guiding-centre theory and conservation of the magnetic moment. `vlasov1d`: a semi-Lagrangian Vlasov-Poisson solver; check: the Landau damping rate of a Langmuir wave against the analytic root. `pic1d`: a particle-in-cell code; check: the growth rate of the two-stream instability. `dispersion`: solves the cold-plasma dispersion relation; check: cut-offs and resonances in the CMA diagram. `mhd1d`: a one-dimensional MHD solver; check: the Brio-Wu shock tube against published solutions.

**Recent research.** Magnetic reconnection observed at the electron scale by NASA's Magnetospheric Multiscale mission (Burch et al., Science, 2016), with the full story in E11. Laser-driven plasma accelerators (E9). Inertial confinement fusion reached ignition at NIF on 5 December 2022 (E10). Open problems: the theory of collisionless shocks, turbulence in magnetized plasmas, and the energy partition between electrons and ions.

**Sources.** Chen, *Introduction to Plasma Physics and Controlled Fusion* (3rd edition, 2016); Bellan, *Fundamentals of Plasma Physics* (2006); Fitzpatrick, *Plasma Physics: An Introduction* (2014).

**Lean.** Lean boxes check the guiding-centre drift formulas, the cold-plasma dispersion relation as an algebraic identity, and the Landau contour integral for a Maxwellian, using Mathlib's complex analysis and Gaussian integrals. The Vlasov equation and MHD stability have little support: Mathlib has no kinetic PDE theory (see math3:N31 Kinetic Theory for the mathematics). Physlib has no plasma folder. Units of every displayed equation are checked.

**Links.** Uses math3:N5 Complex Analysis, math3:N31 Kinetic Theory and math3:C18 Continuum Mechanics and Fields. Opens E10 Fusion Plasma Physics and E11 Space and Astrophysical Plasmas; connects to A16 and B6.

### E9 Accelerator and Beam Physics

```yaml
code: E9
title: Accelerator and Beam Physics
slug: accelerator-and-beam-physics
shelf: E
level: graduate
prereqs: [E5]
math3: []
pages: 400
physh: ["Accelerators & Beams"]
status: planned
state: 2026-12
```

**Why read it.** Accelerators found the Higgs boson, make the brightest X-rays and treat cancer. This volume explains how a ring of magnets keeps a beam of particles together for billions of turns, what limits the collision rate, and how a beam of electrons can make laser light at X-ray wavelengths.

**Milestone.** The Courant-Snyder theory of transverse beam motion, used to compute the emittance and luminosity of a collider from its published parameters, and the gain length of a free-electron laser.

**Chapters.** 1 Why accelerate: what sets the energy and intensity a physicist needs? A short history from Cockcroft-Walton to the LHC. 2 Acceleration: how does a field give energy to a beam? Electrostatic, RF cavities, linacs. 3 Transverse motion: how do magnets focus a beam? Dipoles, quadrupoles, transfer matrices, strong focusing. 4 Betatron motion: what is the shape of the beam? Courant-Snyder parameters, tune, emittance. 5 Longitudinal motion: why do particles bunch? Phase stability and synchrotron oscillations. 6 Errors and resonances: why does a ring lose its beam? Closed orbit errors, resonances, chromaticity, dynamic aperture. 7 Radiation in rings: why do electron rings shrink their beams? Radiation damping and equilibrium emittance (synchrotron radiation from E5). 8 Collective effects: how does a beam act on itself? Space charge, wakefields, impedance and instabilities. 9 Colliders: how many collisions do you get? Luminosity, beam-beam effects, the LHC and the HL-LHC. 10 Light sources and free-electron lasers: how does an electron beam make X-ray laser light? Undulators, SASE, the gain length. 11 Plasma and advanced accelerators: can a plasma replace a kilometre of RF? Laser and beam-driven wakefield acceleration. 12 Accelerators in society: how are beams used in medicine and industry? Proton therapy (B5), isotopes, spallation sources.

**Experiments.** Real data: LHC beam parameters and luminosity from the Particle Data Group's review of high-energy collider parameters and from CERN public reports; collision data from CERN Open Data used to measure the luminosity-weighted event rate of a known process; published parameters of synchrotron light sources and X-ray FELs (LCLS, European XFEL, SwissFEL); the laser-plasma acceleration of electrons to 7.8 GeV at the BELLA centre (Gonsalves et al., Physical Review Letters, 2019); the proton-driven plasma wakefield acceleration at AWAKE (Adli et al., Nature, 2018). Open accelerator codes used for comparison: MAD-X and Xsuite from CERN.

**Simulations.** `lattice`: tracks particles through a FODO lattice with transfer matrices; check: the tune and β functions against Courant-Snyder theory, and the stability condition |trace M| < 2. `synchro`: longitudinal tracking; check: the synchrotron tune and the separatrix. `damping`: radiation damping in an electron ring; check: the equilibrium emittance against the analytic formula. `luminosity`: computes luminosity from beam parameters; check: published LHC design values. `fel1d`: a one-dimensional FEL model; check: the gain length and saturation power against the Pierce parameter formulas. `wakefield`: a quasi-static model of a plasma wake; check: the linear wake amplitude and the dephasing length.

**Recent research.** The LHC found the Higgs boson in 2012 and ran its third run to the end of June 2026. Long Shutdown 3 started in July 2026, and the High-Luminosity LHC is planned to start beam operation in June 2030. The CERN Council updated the European Strategy for Particle Physics on 22 May 2026: the electron-positron Future Circular Collider (FCC-ee) is the preferred next flagship, with a decision on it targeted for 2028. Laser-plasma accelerators reached 7.8 GeV electrons in 2019 (BELLA). Proton-driven wakefields were shown at AWAKE in 2018. X-ray free-electron lasers deliver attosecond pulses (Duris et al., Nature Photonics, 2020), with the science in E13. Open problems: beam quality and efficiency of plasma accelerators, cost and power of future colliders, and the muon collider concept.

**Sources.** Wiedemann, *Particle Accelerator Physics* (4th edition, 2015); Lee, *Accelerator Physics* (3rd edition, 2012); Kim, Huang and Lindberg, *Synchrotron Radiation and Free-Electron Lasers* (2017).

**Lean.** Lean boxes check the transfer matrix algebra (determinant one, the stability condition from the trace), the Courant-Snyder invariant, and the luminosity formula for Gaussian beams with Mathlib's Gaussian integrals. Symplectic maps are in Mathlib only in part (math3:G16 gives the mathematics). Collective effects and FEL theory have little support. Units of every displayed equation are checked.

**Links.** Uses math3:A1 Linear Algebra, math3:G16 Symplectic Geometry and math3:N4 Ordinary Differential Equations. Opens no volume on the catalogue; connects to H6 Experimental Particle Physics, H11 The Higgs Boson and Collider Physics, B5 Medical Physics and E13 (see Proposed changes).

## Research

### E10 Fusion Plasma Physics

```yaml
code: E10
title: Fusion Plasma Physics
slug: fusion-plasma-physics
shelf: E
level: research
prereqs: [E8]
math3: []
pages: 420
physh: ["Plasma Physics", "Energy Science & Technology"]
status: planned
state: 2026-12
```

**Why read it.** On 5 December 2022 a laser experiment released more fusion energy than the laser light it absorbed, for the first time. Magnetic confinement machines are being built by governments and companies. This volume gives you the physics to judge their claims: what it takes to burn a plasma, what limits each design, and what the measured numbers say.

**Milestone.** The Lawson criterion and the triple product, derived from the power balance of a burning plasma, and the measured state of December 2026: NIF ignition and its record shots, the JET deuterium-tritium records, the long pulses of EAST, WEST and Wendelstein 7-X, and the schedules of ITER and SPARC.

**Chapters.** 1 Fusion reactions: which fuel and why? Cross-sections, reactivity, the Gamow peak, D-T, D-D and p-B11. 2 Power balance: when does a plasma heat itself? Bremsstrahlung, alpha heating, the Lawson criterion and ignition. 3 Inertial confinement: how do you compress a pellet to a hundred times the density of lead? Implosion physics, hydrodynamic instabilities, laser-plasma interaction. 4 NIF ignition: what happened on 5 December 2022? The target design, the measured yields and target gain, and what fuel gain and wall-plug gain mean. 5 Tokamak equilibrium: how does a torus hold a plasma? The Grad-Shafranov equation, safety factor, plasma shaping. 6 Stability limits: why do tokamaks disrupt? Beta and density limits, tearing modes, ELMs and disruptions. 7 Transport: why is confinement worse than theory first said? Neoclassical transport, turbulence, scaling laws (IPB98(y,2)), H-mode. 8 Heating and current drive: how do you heat a plasma to 150 million kelvin? Neutral beams, RF waves, alpha particles. 9 Plasma-wall interaction: what does the plasma do to the wall? Divertors, tungsten walls, tritium retention. 10 Stellarators: can a twisted coil avoid the current? Quasi-symmetry, optimization, Wendelstein 7-X. 11 High-field and compact designs: does a stronger magnet make a smaller reactor? High-temperature superconducting magnets and SPARC. 12 From experiment to power plant: what is still missing? Tritium breeding, materials under neutron load, the economics, and open problems.

**Experiments.** Real data: NIF shot yields as published by LLNL (3.15 MJ from 2.05 MJ of laser energy on 5 December 2022; 3.88 MJ in July 2023; 5.2 MJ in February 2024; 8.6 MJ from 2.08 MJ on 7 April 2025, a target gain of about 4.1); the JET record of 69 MJ of fusion energy in a 5.2 s pulse on 3 October 2023, from the final D-T campaign (DTE3); the EAST high-confinement pulse of 1,066 s (20 January 2025) and the WEST pulse of 1,337 s (12 February 2025); the Wendelstein 7-X triple product above 3 × 10²¹ m⁻³ keV s sustained for 43 s in the OP 2.3 campaign (May 2025), and its 1.8 GJ energy turnover in a 360 s discharge; the IPB98(y,2) confinement scaling and its published coefficients; D-T and D-D reactivities from the published Bosch-Hale fits; open codes for comparison: FreeGS (free-boundary Grad-Shafranov) and SIMSOPT and DESC (stellarator optimization).

**Simulations.** `reactivity`: computes ⟨σv⟩ from cross-sections by Maxwellian averaging; check: the Bosch-Hale values at 10 and 20 keV. `lawson`: the 0D power balance; check: the ignition triple product near 3 × 10²¹ m⁻³ keV s for D-T. `implosion`: a 1D Lagrangian hydrodynamic model of a spherical implosion; check: the self-similar Guderley solution and mass conservation. `gradshafranov`: solves the Grad-Shafranov equation for a shaped tokamak; check: the Solov'ev analytic equilibrium. `scaling`: fits the IPB98(y,2) law to a published table; check: the fit reproduces the published exponents within their errors. `fieldline`: traces field lines in a simple stellarator field; check: rotational transform against the analytic value for a model field.

**Recent research.** Inertial fusion: NIF reached ignition on 5 December 2022 (3.15 MJ from 2.05 MJ) and its record so far is 8.6 MJ from 2.08 MJ on 7 April 2025, a target gain of about 4.1; the fuel gain is far larger because only a small part of the laser energy reaches the fuel, and the wall-plug energy of the lasers is about 300 MJ, so NIF is not a power plant. Magnetic fusion: JET produced 59 MJ in 2021 and 69 MJ in its final campaign in 2023, and stopped plasma operation at the end of December 2023. EAST held an H-mode plasma for 1,066 s in January 2025, and WEST held a plasma for 1,337 s in February 2025. Wendelstein 7-X set a record triple product for long pulses in May 2025. ITER published a new baseline in 2024: start of research operation in 2034, full magnetic energy in 2036 and deuterium-tritium operation in 2039, with a tungsten first wall in place of beryllium; the last vacuum-vessel sector was delivered in October 2026. Private programs: Commonwealth Fusion Systems tested a 20 T high-temperature superconducting magnet in 2021 and is assembling SPARC in Devens, Massachusetts, with first plasma targeted for 2027 (eight of the 18 toroidal field magnets were installed by September 2026). Stellarator companies (Proxima Fusion, Type One Energy, Thea Energy) have designs and raised funds but no operating machine. Claims from other companies that are not in peer-reviewed papers are listed in the volume as company statements only. Open problems: disruption avoidance, the divertor heat load, tritium breeding, materials under 14 MeV neutrons, and the gap from scientific gain to net electricity.

**Sources.** Freidberg, *Plasma Physics and Fusion Energy* (2007); Wesson, *Tokamaks* (4th edition, 2011); Atzeni and Meyer-ter-Vehn, *The Physics of Inertial Fusion* (2004); Helander, "Theory of plasma confinement in non-axisymmetric magnetic fields" (Reports on Progress in Physics, 2014).

**Lean.** Lean can state the 0D power balance and check the algebra of the Lawson criterion and the triple product, with units. The Grad-Shafranov equation can be stated, and the Solov'ev solution checked by computation, with Mathlib's multivariable calculus. Transport, stability and turbulence have little support, because they rest on numerical models and measured scaling laws, not theorems. Physlib has no fusion or plasma content.

**Links.** Uses math3:N9 Partial Differential Equations and math3:C10 Numerical PDE. Opens no volume on the catalogue; connects to B9 Nuclear Energy and Radiation, B2 Energy and Environmental Physics, and E11 for the shared plasma theory.

### E11 Space and Astrophysical Plasmas

```yaml
code: E11
title: Space and Astrophysical Plasmas
slug: space-and-astrophysical-plasmas
shelf: E
level: research
prereqs: [E8, A3]
math3: []
pages: 400
physh: ["Plasma Physics", "Gravitation, Cosmology & Astrophysics"]
status: planned
state: 2026-12
```

**Why read it.** Space is not empty: a wind of plasma blows from the Sun past every planet, and spacecraft have now flown through it and through the Sun's corona. This volume uses their data to teach the plasma physics of the heliosphere and of distant objects, where no laboratory can reach.

**Milestone.** Parker's solar wind solution and the physics of magnetic reconnection, both tested against spacecraft data that the reader downloads and analyses (Parker Solar Probe, Magnetospheric Multiscale, Wind and Voyager).

**Chapters.** 1 The plasma universe: where are plasmas in space? Scales from the ionosphere to galaxy clusters. 2 The solar corona: why is it hotter than the surface? The coronal heating problem and the candidate mechanisms. 3 The solar wind: why does the corona blow away? Parker's solution, the spiral magnetic field, fast and slow wind. 4 Turbulence in the solar wind: how does energy cascade? Kolmogorov and kinetic ranges, measured spectra. 5 Magnetic reconnection: how does a plasma release magnetic energy? Sweet-Parker, fast reconnection, the electron diffusion region. 6 Collisionless shocks: how does a shock form without collisions? Bow shocks, particle acceleration. 7 Magnetospheres: how does Earth's field shield it? The magnetopause, radiation belts, substorms and aurorae. 8 Particle acceleration: where do cosmic rays get their energy? Diffusive shock acceleration and the power-law spectrum. 9 The heliosphere's edge: where does the Sun's influence end? The termination shock and heliopause, crossed by Voyager 1 (2012) and Voyager 2 (2018). 10 Astrophysical dynamos: where do cosmic magnetic fields come from? Mean-field and turbulent dynamos. 11 Plasmas around compact objects: what powers jets and pulsar winds? Force-free fields and relativistic MHD (accretion physics in A16).

**Experiments.** Real data: Parker Solar Probe, Wind, ACE and Magnetospheric Multiscale (MMS) data from NASA's Space Physics Data Facility (CDAWeb); Solar Orbiter data from the ESA Solar Orbiter Archive; Voyager magnetometer and plasma data; OMNIWeb solar wind data for Parker spiral and turbulence analyses; geomagnetic indices (Kp, Dst) for storms. The reader computes the turbulence spectrum of the solar wind, finds a reconnection event in MMS data, and measures the Parker spiral angle.

**Simulations.** `parker`: solves Parker's wind equation; check: the critical point and the transonic solution. `turbspec`: computes spectra from magnetometer data with Welch's method; check: the -5/3 slope in the inertial range on synthetic Kolmogorov signals. `reconnect2d`: a 2D resistive MHD model of reconnection; check: the Sweet-Parker rate scaling with Lundquist number. `dsa`: a Monte Carlo model of diffusive shock acceleration; check: the power-law index against the compression ratio formula. `dipoletrace`: traces particles in a dipole field; check: bounce and drift periods against the adiabatic theory.

**Recent research.** Parker Solar Probe crossed into the corona in 2021 (Kasper et al., Physical Review Letters, 2021), found magnetic switchbacks (Bale et al., Nature, 2019; Kasper et al., Nature, 2019), and made its closest approach on 24 December 2024, about 6.1 million km from the solar surface at about 692,000 km/h. MMS observed reconnection at the electron scale (Burch et al., Science, 2016). Solar Orbiter, launched in 2020, combines remote and in-situ data. Voyager 1 (2012) and Voyager 2 (2018) crossed the heliopause. Open problems: coronal heating, the origin of switchbacks, the onset of fast reconnection, and the partition of energy in collisionless shocks.

**Sources.** Kivelson and Russell, *Introduction to Space Physics* (1995); Kulsrud, *Plasma Physics for Astrophysics* (2005); Priest, *Magnetohydrodynamics of the Sun* (2014); Yamada, Kulsrud and Ji, "Magnetic reconnection" (Reviews of Modern Physics, 2010).

**Lean.** Lean boxes check the critical point analysis of Parker's equation and the algebra of the shock jump conditions (Rankine-Hugoniot) for MHD. Turbulence and reconnection have little support: they rest on simulations and data, not theorems. Units of every displayed equation are checked.

**Links.** Uses math3:C44 Geophysical Fluid Dynamics and math3:N4 Ordinary Differential Equations. Opens A19 The Sun and Space Weather; connects to A16 and X4.

### E12 Nanophotonics and Metamaterials

```yaml
code: E12
title: Nanophotonics and Metamaterials
slug: nanophotonics-and-metamaterials
shelf: E
level: research
prereqs: [E7, C2]
math3: []
pages: 400
physh: ["Atomic, Molecular & Optical", "Condensed Matter, Materials & Applied Physics"]
status: planned
state: 2026-12
```

**Why read it.** Diffraction says that a lens cannot focus light below about half a wavelength. Structures smaller than the wavelength break that rule: metal surfaces guide light as plasmons, periodic crystals forbid light in a band of colours, and flat surfaces of nanoposts act as lenses. This volume teaches the physics and the computation of these structures.

**Milestone.** The photonic band structure of a two-dimensional crystal computed and compared with measured transmission, and a metasurface lens designed from the phase of its unit cells, with its focusing checked by simulation.

**Chapters.** 1 Light below the wavelength: why does diffraction limit optics, and how can it be beaten? Evanescent waves and near fields. 2 Metals at optical frequencies: why is gold yellow? The Drude model and interband transitions, measured permittivities. 3 Surface plasmons: how does light ride on a metal surface? Dispersion, propagation length, excitation. 4 Localized plasmons: why are gold nanoparticles red? Quasi-static resonances and field enhancement, SERS. 5 Photonic crystals: can a crystal forbid light? Bloch modes, band gaps, defect cavities (band theory from C2). 6 Computing light in structures: how do you solve Maxwell's equations on a nanostructure? FDTD, plane-wave expansion, finite elements. 7 Metamaterials: can a material have negative refraction? Effective media, magnetic response from split rings, cloaking. 8 Metasurfaces: can a flat sheet be a lens? Generalized Snell's law, phase gradients, metalenses. 9 Nano-emitters: why does a cavity change how fast an atom emits? The Purcell effect, local density of states. 10 Topological photonics: can light flow without backscattering? Photonic Chern insulators and edge states (topology in C10, X8). 11 Open problems: losses, fabrication and the limits of what nanostructures can do.

**Experiments.** Real data: optical constants of gold, silver and silicon from refractiveindex.info (Johnson and Christy 1972 and later data sets); the colours of gold colloids measured with a phone spectrometer (E3) and compared with Mie theory; published transmission spectra of photonic crystal slabs; the first metalens at visible wavelengths (Khorasaninejad et al., Science, 2016) re-analysed from its published focal spots; the topological insulator laser (Bandres et al., Science, 2018); the edge states of a microwave photonic crystal (Wang, Chong, Joannopoulos and Soljačić, Nature, 2009). Open codes for comparison: MEEP (FDTD) and MPB (band structures) from MIT.

**Simulations.** `drude`: fits Drude-Lorentz models to measured permittivities; check: the plasma frequency of silver near published values. `spp`: computes surface plasmon dispersion; check: the asymptote at ω_p/√2 for a Drude metal in air. `pwe`: a plane-wave expansion band solver for 2D crystals; check: published band gaps of a square lattice of rods. `fdtd2d`: an FDTD solver with absorbing boundaries; check: the transmission of a slab against the transfer-matrix result. `metalens`: designs a phase profile and propagates the field; check: the focal length and the diffraction-limited spot size. `purcell`: computes the Purcell factor of a cavity; check: the formula F = (3/4π²)(λ/n)³ Q/V.

**Recent research.** Metasurfaces and metalenses since about 2011 (generalized laws of refraction by Yu et al., Science, 2011; metalenses by Khorasaninejad et al., 2016). Topological photonics, reviewed by Ozawa et al. (Reviews of Modern Physics, 2019), and topological lasers (2018). Plasmonic and dielectric nanoantennas for sensing and single-photon sources. Open problems: loss in metals, efficient large-area metasurfaces, nonlinear and time-varying metamaterials, and the fundamental bounds on what a structure of given size can do.

**Sources.** Novotny and Hecht, *Principles of Nano-Optics* (2nd edition, 2012); Joannopoulos, Johnson, Winn and Meade, *Photonic Crystals: Molding the Flow of Light* (2nd edition, 2008); Maier, *Plasmonics: Fundamentals and Applications* (2007); Ozawa et al., "Topological photonics" (Reviews of Modern Physics, 2019).

**Lean.** Lean boxes check Bloch's theorem for a one-dimensional periodic medium and the transfer-matrix band condition, the surface plasmon dispersion relation, and the Purcell formula as algebra. Band gaps in 2D and 3D rest on numerical computation and have little support. Units of every displayed equation are checked.

**Links.** Uses math3:C42 Electromagnetic Waves and Photonics, math3:N12 Spectral Theory and math3:C10 Numerical PDE. Opens X8 Topology across Physics; connects to C10, Q13 and B14.

### E13 Attosecond and Strong-Field Physics

```yaml
code: E13
title: Attosecond and Strong-Field Physics
slug: attosecond-and-strong-field-physics
shelf: E
level: research
prereqs: [E7, Q4, F5]
math3: []
pages: 380
physh: ["Atomic, Molecular & Optical"]
status: planned
state: 2026-12
```

**Why read it.** Electrons move in atoms on the scale of attoseconds, 10⁻¹⁸ s. Light pulses that short became possible in 2001, and the 2023 Nobel Prize in Physics went to Pierre Agostini, Ferenc Krausz and Anne L'Huillier for them. This volume explains how an intense laser pulls an electron out of an atom and throws it back, how that makes attosecond flashes, and how those flashes film electron motion.

**Milestone.** The three-step model of high-harmonic generation, with the cut-off law I_p + 3.17 U_p derived from classical trajectories and checked against a numerical solution of the time-dependent Schrödinger equation, and the reconstruction of an attosecond pulse from a simulated streaking trace.

**Chapters.** 1 Atoms in strong fields: when is a laser field strong? Atomic units, the Keldysh parameter, multiphoton and tunnel ionization. 2 Tunnel ionization: how fast does an electron leave? ADK rates, and the debate on tunnelling time. 3 Above-threshold ionization: why do electrons absorb more photons than they need? Photoelectron spectra and rescattering plateaus. 4 The three-step model: how does an electron make a high harmonic? Ionization, acceleration, recombination; short and long trajectories; the cut-off law. 5 Quantum theory of HHG: what does the Lewenstein model add? The strong-field approximation and saddle points. 6 Phase matching of high harmonics: how do many atoms add up? Macroscopic propagation and the limits of flux. 7 Making attosecond pulses: how do you isolate one flash? Pulse trains, gating, few-cycle drivers, carrier-envelope phase. 8 Measuring attosecond pulses: how do you time a flash shorter than any detector? Streaking, RABBITT, FROG-CRAB. 9 Attosecond spectroscopy: how long does photoemission take? Delays in photoemission, transient absorption, electron dynamics in molecules. 10 Solids in strong fields: can a crystal make harmonics? High harmonics from solids and lightwave electronics. 11 Attosecond X-ray sources: what do free-electron lasers add? Isolated attosecond pulses from XFELs (FEL physics in E9). 12 Open problems: tunnelling time, correlated electron dynamics and charge migration.

**Experiments.** Real data from published experiments: the first attosecond pulse trains (Paul et al., Science, 2001) and isolated pulses (Hentschel et al., Nature, 2001); the 43 as pulses from ETH Zürich (Gaumnitz et al., Optics Express, 2017); the delay in photoemission from neon (Schultze et al., Science, 2010); real-time observation of valence electron motion by transient absorption (Goulielmakis et al., Nature, 2010); high harmonics from a solid (Ghimire et al., Nature Physics, 2011); isolated attosecond X-ray pulses from an XFEL (Duris et al., Nature Photonics, 2020). Ionization potentials from the NIST Atomic Spectra Database. The Nobel Committee's scientific background of 2023 is used as a map of the field.

**Simulations.** `keldysh`: computes the Keldysh parameter and ADK rates; check: the tunnel limit of the PPT formula. `trajectories`: classical electron trajectories in a laser field; check: the maximum return energy 3.17 U_p. `tdse1d`: a split-operator solver of the 1D time-dependent Schrödinger equation with a soft-core potential; check: the norm, the ground-state energy and the harmonic cut-off. `lewenstein`: the strong-field approximation dipole; check: agreement with `tdse1d` on the plateau and cut-off. `streaking`: simulates streaking traces; check: the reconstructed pulse length of a known input pulse.

**Recent research.** The 2023 Nobel Prize in Physics went to Pierre Agostini, Ferenc Krausz and Anne L'Huillier "for experimental methods that generate attosecond pulses of light for the study of electron dynamics in matter". Isolated pulses reached 43 as in 2017 (Gaumnitz et al.). X-ray free-electron lasers made isolated attosecond pulses with gigawatt peak power (Duris et al., 2020). Lightwave electronics drives currents in solids at optical frequencies (Schiffrin et al., Nature, 2013). Open problems: the meaning and measurement of tunnelling time, the role of electron correlation in photoemission delays, charge migration in molecules, and brighter table-top sources.

**Sources.** Krausz and Ivanov, "Attosecond physics" (Reviews of Modern Physics, 2009); Corkum, "Plasma perspective on strong field multiphoton ionization" (Physical Review Letters, 1993); Chang, *Fundamentals of Attosecond Optics* (2011); the Nobel Committee for Physics, scientific background to the 2023 prize (2023).

**Lean.** Lean boxes check the classical return-energy maximum 3.17 U_p as a calculus problem (Mathlib can verify the derivative conditions; the numerical maximum is checked by interval arithmetic in the build), and the norm conservation of the split-operator scheme as a unitarity statement. The strong-field approximation and ionization theory have little support, as they rest on asymptotic approximations without a formal error bound.

**Links.** Uses math3:C14 Quantum Mechanics and math3:N23 Special Functions, Asymptotics and Approximation. Opens no volume on the catalogue; connects to E9 for X-ray FELs, Q4 and B7 Chemical Physics.

### E14 Advanced Accelerators and Light Sources

```yaml
code: E14
title: Advanced Accelerators and Light Sources
slug: advanced-accelerators-and-light-sources
shelf: E
level: research
prereqs: [E8, E9]
math3: []
pages: 380
physh: ["Accelerators & Beams", "Plasma Physics"]
status: planned
state: 2026-12
```

**Why read it.** E9 teaches how accelerators work. This volume is about the research that makes the next ones: accelerators in a plasma that are a thousand times shorter, X-ray lasers that make pulses a few hundred attoseconds long, storage rings that make the brightest X-ray beams, and the beam physics of the colliders that the field plans after the LHC. Physicists in many fields use these machines; this volume is for those who build them.

**Milestone.** The energy gain of a laser plasma wakefield accelerator estimated from the plasma density with the scaling laws of the field, and compared with the published result of 7.8 GeV electrons from a 20 cm plasma (Gonsalves and colleagues, Physical Review Letters 2019), with a one-dimensional simulation of your own that shows the wake and the trapped electrons.

**Chapters.** 1 Limits of radio-frequency accelerators: why are colliders so large? Breakdown fields, synchrotron radiation and cost. 2 Plasma wakefields: how does a plasma wave accelerate electrons? The idea of Tajima and Dawson (1979), the wave-breaking field and the linear wake. 3 Laser-driven wakefields: how do you drive a wake with light? The bubble regime, injection, dephasing and guiding. 4 Beam-driven wakefields: how do you drive a wake with a particle beam? FACET at SLAC and the proton-driven AWAKE experiment at CERN. 5 Beam quality: why is a high energy not enough? Emittance, energy spread and the stability of plasma accelerators. 6 Free-electron lasers: how does a beam of electrons make a laser? The undulator, the FEL instability, self-amplified spontaneous emission and the FEL parameter. 7 X-ray free-electron lasers: what can a bright X-ray pulse see? LCLS, the European XFEL and others, seeding, and attosecond modes. 8 Storage rings of the fourth generation: how do you make a ring as bright as possible? Multi-bend achromat lattices, MAX IV and ESRF-EBS. 9 Energy recovery: how can a linac give its energy back? Energy recovery linacs and their uses. 10 Future colliders: what comes after the LHC? The beam physics of circular and linear electron-positron colliders and of a muon collider, with ionization cooling (MICE). 11 Machine learning and control: how do accelerators tune themselves? Optimization and virtual diagnostics.

**Experiments.** No home experiments with beams; the labs use open data and simulations. Data labs: published wakefield spectra from open data releases where available; the FEL gain curve from the published data of a free-electron laser, fitted with the one-dimensional FEL theory; the brightness of light sources from the published tables of the facilities.

**Simulations.** `wake1d`: a one-dimensional particle-in-cell code of a laser wake; the checks are the linear wake against the analytic formula and the cold wave-breaking field. `fel1d`: the one-dimensional FEL equations; the checks are the gain length against the FEL parameter formula and saturation near the predicted power. `lattice`: linear optics of a ring with matrices; the check is the tune and beta functions of a textbook FODO lattice.

**Recent research.** Laser plasma accelerators reached 7.8 GeV in 20 cm (Gonsalves and colleagues, 2019), and the proton-driven AWAKE experiment accelerated electrons in a wake driven by the CERN SPS beam (Adli and colleagues, Nature 2018). Attosecond X-ray pulses from a free-electron laser were shown at LCLS (Duris and colleagues, Nature Photonics 2020). MAX IV and ESRF-EBS showed the multi-bend achromat lattice, and other rings follow. MICE showed ionization cooling of muons (Nature 2020). CERN completed the feasibility study of the Future Circular Collider in 2025. Open problems: the stability, efficiency and repetition rate of plasma accelerators, and the cost of the next collider.

**Sources.** Wiedemann, *Particle Accelerator Physics* (4th edition, 2015); Esarey, Schroeder and Leemans, "Physics of laser-driven plasma-based electron accelerators" (Reviews of Modern Physics 2009); Pellegrini, Marinelli and Reiche, "The physics of x-ray free-electron lasers" (Reviews of Modern Physics 2016).

**Lean.** Little support. The linear beam optics of chapter 8 are matrix products that Mathlib can state, and the stability condition of a periodic lattice (the trace of the one-turn matrix between minus 2 and 2) is a Lean box target. The plasma physics has no formal support.

**Links.** Math 3.0: none beyond the closure of E8 and E9. Recalls E8 and E9. Supports H11 and the future colliders of H12, and the light sources used in C and B.

## Coverage

The `physh` fields of shelf E cover eight APS PhySH disciplines. The table gives the volumes at each level; coverage.md has the full table across all shelves.

| PhySH discipline | Undergraduate | Graduate | Research |
| --- | --- | --- | --- |
| General Physics | E1, E2, E4 | E5 | |
| Atomic, Molecular & Optical | E3, E4 | E5, E6, E7 | E12, E13 |
| Condensed Matter, Materials & Applied Physics | E2 | E6 | E12 |
| Nonlinear Dynamics | | E7 | |
| Plasma Physics | | E8 | E10, E11 |
| Accelerators & Beams | | E5, E9 | |
| Energy Science & Technology | | | E10 |
| Gravitation, Cosmology & Astrophysics | | | E11 |

Plasma Physics and Accelerators & Beams have their main homes here. Plasma Physics has a graduate volume (E8) and two research volumes (E10, E11). Accelerators & Beams has graduate volumes here (E5 for the radiation of beams, E9 for beam physics) but no research volume on this shelf. coverage.md expects its research home on shelf H (H11 and H13), where the beam is a tool for particle physics, not the subject; proposed change 1 gives the discipline a research volume of its own. Atomic, Molecular & Optical shares its home with shelf Q: shelf E gives the classical and laser side of optics, shelf Q the quantum side. The other disciplines have their main homes on other shelves, and shelf E adds to them through electronics and photonic devices (Condensed Matter), fusion energy (Energy Science & Technology) and space plasmas (Gravitation, Cosmology & Astrophysics).

## Concept homes

| Concept, law, effect or experiment | Home |
| --- | --- |
| Coulomb's law, electric field, Gauss's law | E1 |
| Electric potential, capacitance, dielectrics (first treatment) | E1 |
| Lorentz force, Hall effect (as a measurement), Biot-Savart and Ampère's laws | E1 |
| Faraday's law, Lenz's law, inductance | E1 |
| Displacement current and Maxwell's equations | E1 |
| Millikan oil-drop experiment | E1 |
| Thévenin and Norton theorems, op-amps, transistor circuits | E2 |
| Johnson-Nyquist noise and shot noise as measured quantities | E2 (the fluctuation-dissipation theorem behind them: T5) |
| Sampling theorem in the lab, lock-in detection | E2 |
| Snell's law, Fermat's principle, ray matrices | E3 |
| Polarization, Malus's law, Brewster's angle, Fresnel equations | E3 |
| Interference, coherence, Michelson and Fabry-Pérot interferometers | E3 |
| Fraunhofer and Fresnel diffraction, Fourier optics | E3 |
| Dispersion and the Lorentz oscillator model | E3 |
| Method of images, multipole expansion | E4 |
| Poynting's theorem, Maxwell stress tensor | E4 |
| Waveguides and resonant cavities | E4 |
| Retarded potentials, Liénard-Wiechert fields, Larmor's formula | E4 |
| Dipole antennas, Rayleigh and Thomson scattering | E4 |
| Covariant form of Maxwell's equations, field tensor | E4 |
| Kramers-Kronig relations | E5 |
| Mie scattering, optical theorem (classical) | E5 |
| Synchrotron and undulator radiation spectra | E5 |
| Cherenkov radiation, transition radiation | E5 |
| Radiation reaction, Abraham-Lorentz-Dirac and Landau-Lifshitz equations | E5 |
| Stimulated emission and laser threshold, rate equations | E6 |
| Gaussian beams and optical resonators | E6 |
| Optical fibres and waveguide modes | E6 |
| Mode locking, chirped pulse amplification | E6 |
| Optical frequency comb | E6 (optical clocks: Q12) |
| Nonlinear susceptibility, second-harmonic generation, phase matching | E7 |
| Kerr effect, self-phase modulation, optical solitons in fibre | E7 |
| Supercontinuum, stimulated Raman and Brillouin scattering | E7 |
| Microresonator Kerr combs, Lugiato-Lefever equation | E7 |
| Spontaneous parametric down-conversion (classical and device side) | E7 (squeezing and entangled photons: Q6) |
| Debye length, plasma frequency, plasma parameter | E8 |
| Guiding-centre drifts, magnetic mirror | E8 |
| Magnetohydrodynamics, Alfvén waves | E8 |
| Vlasov equation, Landau damping, two-stream instability | E8 |
| Langmuir probes, sheaths and the Bohm criterion | E8 |
| Strong focusing, betatron motion, Courant-Snyder theory | E9 |
| Emittance, luminosity, radiation damping | E9 |
| Free-electron laser (SASE) | E9 |
| Plasma wakefield acceleration | E9 |
| Lawson criterion, triple product, ignition | E10 |
| Inertial confinement fusion and NIF | E10 |
| Tokamak, Grad-Shafranov equation, H-mode, disruptions | E10 |
| Stellarator and quasi-symmetry | E10 |
| Parker solar wind | E11 |
| Magnetic reconnection | E11 |
| Collisionless shocks, diffusive shock acceleration | E11 |
| Magnetospheres and the heliopause | E11 |
| Surface plasmons, localized plasmon resonances | E12 |
| Photonic crystals and photonic band gaps | E12 |
| Metamaterials, negative refraction, metasurfaces, metalenses | E12 |
| Purcell effect | E12 |
| Topological photonics | E12 (topology in general: C10, X8) |
| Keldysh parameter, tunnel ionization, above-threshold ionization | E13 |
| High-harmonic generation and the three-step model | E13 |
| Attosecond streaking and RABBITT | E13 |

Concepts recalled on this shelf with their homes elsewhere: Lorentz transformations (R1), the Higgs boson (H11), the pn junction and semiconductor devices (C5), band theory (C1, C2), quantum theory of light and squeezing (Q6), atomic structure (Q4), optical clocks (Q12), gravitational-wave interferometers (R5), accretion disks and relativistic jets (A16), the Sun's interior and space weather forecasting (A19), the Boltzmann equation and transport coefficients (T3), and the fluctuation-dissipation theorem (T5).

## Proposed changes

Applied to the catalogue on 2026-12-17: item 1 (E14 is now in the catalogue and planned above) and item 3. Item 2 needs no change.

1. **A research volume for accelerators.** The discipline Accelerators & Beams has a graduate home in E9, and coverage.md expects its research home in H11 and H13. Those volumes use beams to study particles, and no research volume treats beam physics itself. Proposal: add E14 Advanced Accelerators and Light Sources, research, 380 pages, prereqs [E8, E9], physh ["Accelerators & Beams", "Plasma Physics"]. Milestone: the physics and state of plasma wakefield accelerators, X-ray free-electron lasers and their attosecond modes, energy-recovery linacs, and the beam physics of the FCC-ee and of a muon collider. E9 would then open a volume, and E13 could recall its XFEL chapters from there. If the owner prefers to keep the discipline on shelf H, H11 and H13 must name "Accelerators & Beams" in their `physh` fields, or the coverage check fails.
2. **E2 and C5.** E2 uses diodes and transistors as devices before C5 (year 4) gives their physics. This is the usual order in a physics degree, so no change to the catalogue; E2 recalls the band picture in one paragraph and links to C5.
3. **F5 as a prerequisite of E13.** The simulations of E13 solve the time-dependent Schrödinger equation with the split-operator method, and F5 Computational Physics is its home. F5 is not in the closure of [E7, Q4]. Proposal: E13 prereqs [E7, Q4, F5]. F5 is undergraduate (year 2), so the level rule holds.
