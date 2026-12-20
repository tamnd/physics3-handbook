# Shelf M: Mechanics and dynamics

Shelf M holds the physics of motion: Newtonian mechanics, oscillations and waves, analytical and Hamiltonian mechanics, nonlinear dynamics and chaos, fluids, acoustics, elasticity, celestial mechanics, nonlinear waves, turbulence and pattern formation. It starts where the school volumes S15 and S17 stop. M1 Mechanics and M2 Oscillations and Waves are the first-year core of every physics degree: each chapter has a home lab with a phone (phyphox) or cheap parts, and an analysis of real published data. M3 Analytical Mechanics rewrites the same physics with Lagrange and Hamilton, and opens two branches in year 3: M4 Nonlinear Dynamics and Chaos, and M5 Fluid Mechanics, which leads to M6 Acoustics in year 4. Five graduate volumes go deeper: M7 Continuum Mechanics and Elasticity, M8 Hamiltonian Dynamics and Integrable Systems, M9 Celestial Mechanics and Astrodynamics, M10 Nonlinear Waves and Solitons, and M13 Hydrodynamic Stability and Advanced Fluid Dynamics, which leads to M11. Two research volumes end the shelf: M11 Turbulence and M12 Pattern Formation and Self-Organization, both open problems of 2026. The shelf feeds every other shelf. M1 opens E1, T1, A1 and B1; M2 opens E3 and Q1; M3 opens R2 and A7; M5 opens M6, M7, M10, M13, T3, A9, B4 and B6; M7 opens B10. The mathematics comes from Math 3.0 (math3:N1, math3:N4, math3:A1, math3:G16) through the methods volumes F3 and F4. The numerical methods come from F5, and the uncertainty analysis of every lab from F2.

## Summary

| Code | Title | Level | Year | Pages | Milestone |
| --- | --- | --- | --- | --- | --- |
| M1 | Mechanics | undergraduate | 1 | 480 | Kepler's laws from F = ma, checked on real orbits |
| M2 | Oscillations and Waves | undergraduate | 1 | 360 | Normal modes, the wave equation and dispersion, measured |
| M3 | Analytical Mechanics | undergraduate | 2 | 460 | Noether's theorem and Hamilton-Jacobi for the Kepler problem |
| M4 | Nonlinear Dynamics and Chaos | undergraduate | 3 | 400 | Period doubling and Feigenbaum's constant, measured in a circuit |
| M5 | Fluid Mechanics | undergraduate | 3 | 450 | The drag curve of a sphere from Stokes to the drag crisis |
| M6 | Acoustics | undergraduate | 4 | 360 | Acoustic wave equation solved for pipes, resonators and rooms |
| M7 | Continuum Mechanics and Elasticity | graduate | | 450 | Elastic waves, buckling and Griffith fracture from one theory |
| M8 | Hamiltonian Dynamics and Integrable Systems | graduate | | 420 | The KAM theorem and Liouville-Arnold integrability |
| M9 | Celestial Mechanics and Astrodynamics | graduate | | 400 | Orbit determination and the DART deflection reproduced |
| M10 | Nonlinear Waves and Solitons | graduate | | 400 | KdV solved by inverse scattering; rogue waves from NLS |
| M11 | Turbulence | research | | 420 | Kolmogorov's 4/5 law tested on open turbulence data |
| M12 | Pattern Formation and Self-Organization | research | | 380 | Amplitude equations predict the patterns of real experiments |
| M13 | Hydrodynamic Stability and Advanced Fluid Dynamics | graduate | | 420 | The critical Reynolds number 5772 from your own Orr-Sommerfeld solver |

Totals: 13 volumes, 5,400 pages. Undergraduate: 6 volumes, 2,510 pages (year 1: 2 volumes, 840 pages; year 2: 1 volume, 460 pages; year 3: 2 volumes, 850 pages; year 4: 1 volume, 360 pages). Graduate: 5 volumes, 2,090 pages. Research: 2 volumes, 800 pages.

## Undergraduate

### M1 Mechanics

```yaml
code: M1
title: Mechanics
slug: mechanics
shelf: M
level: undergraduate
year: 1
prereqs: [S15]
math3: [math3:N1]
pages: 480
physh: ["General Physics"]
status: planned
```

**Why read it.** At school you used Newton's laws for constant forces and straight lines. In this volume you use calculus and vectors to predict any motion from its forces, and you test each prediction with your own phone and with published data. At the end you can compute the orbit of a planet or a satellite from F = ma and check it against the measured positions.

**Milestone.** Kepler's three laws, derived from Newton's law of gravitation with the conservation of energy and angular momentum, and checked against the measured orbit of Mars (JPL Horizons) and of the International Space Station (CelesTrak orbital elements) within the stated uncertainty.

**Chapters.** Part I, Motion and its laws. 1 Describing motion: how do you know where a falling phone is at each instant? Position, velocity and acceleration as derivatives, and a phone accelerometer record integrated to a trajectory. 2 Motion in two and three dimensions: where does a thrown ball land? Vectors, projectile motion with and without air, and uniform circular motion with its centripetal acceleration. 3 Newton's laws: why does a moving cart stop? Inertia, force, mass and the third law, tested on a cart, with the misconception that motion needs a force. 4 Forces of the everyday world: what holds a book on a slope? Weight, normal force, static and kinetic friction, springs, tension and drag, with free-body diagrams. Part II, Conservation laws. 5 Momentum: what happens when two carts collide? Impulse, conservation of momentum, the centre of mass and the rocket equation. 6 Work and energy: why does a roller coaster need no engine after the first hill? Work, kinetic and potential energy, conservative forces and energy diagrams. 7 Collisions: where does the energy go in a crash? Elastic and inelastic collisions in one and two dimensions, the coefficient of restitution and the centre-of-mass frame. Part III, Rotation. 8 Rotation about a fixed axis: why does a full can roll faster than an empty one? Angular velocity, torque, moment of inertia and rolling without slipping. 9 Angular momentum: why does a skater spin faster with the arms in? Conservation of angular momentum and the precession of a spinning wheel. 10 Statics: when does a ladder slip? Equilibrium of forces and torques, centre of gravity, levers and stability. Part IV, Gravitation and frames. 11 Universal gravitation: why does the Moon fall? Newton's Moon test, the shell theorem, g at the surface of the Earth and the Cavendish measurement of G. 12 Orbits: why are orbits ellipses? The Kepler problem solved with energy and angular momentum, the effective potential, escape speed and satellite orbits. 13 Accelerated frames: why does a pendulum in a braking bus swing forward? Non-inertial frames, centrifugal and Coriolis forces, the Foucault pendulum, and the limits of Newtonian mechanics that open R1.

**Experiments.** Home labs: (1) a phone in a lift with phyphox records acceleration and air pressure, and the reader integrates the acceleration to a height and compares it with the barometric height; (2) free fall timed with the phyphox acoustic stopwatch from five measured heights, with a fit of h = gt²/2 and an uncertainty on g; (3) a marble on a ruler track as Galileo's inclined plane, timed by sound, and compared with the numbers on Galileo's folio 116v; (4) a phone in a salad spinner with the phyphox centripetal acceleration experiment, a = ω²r, which gives the position of the sensor inside the phone; (5) the friction coefficient from the tilt angle (phyphox inclination) at which a phone starts to slide; (6) coffee filters dropped and filmed, analysed in Tracker, with terminal speed against mass to test the v² drag law; (7) toy-car collisions filmed in slow motion and analysed in Tracker for momentum conservation, and the coefficient of restitution of a bouncing ball from the times between bounce sounds (phyphox inelastic collision experiment); (8) a rolling race of a full can, an empty can and a ball on a board, compared with the moments of inertia; (9) a swivel chair, two water bottles and the phone gyroscope to show conservation of angular momentum. Real data: Galileo's folio 116v on projectile motion (the online edition of Galileo's notes on motion, Max Planck Institute for the History of Science); Newton's Moon test with the numbers of the Principia; Cavendish's 1798 measurements of the density of the Earth (Philosophical Transactions, as tabulated by Stigler 1977); the Apollo 15 hammer and feather film (NASA), analysed for the lunar g; planetary positions from JPL Horizons; ISS orbital elements from CelesTrak.

**Simulations.** `trajectory`: a projectile with quadratic drag by fourth-order Runge-Kutta; it draws the path, and the check is the exact parabola when drag is zero and the measured terminal speed of the filters. `orbit`: a Kepler orbit by velocity Verlet; the checks are energy and angular momentum conserved to 1 part in 10⁸ over 1000 orbits, the period against Kepler's third law, and the fitted ellipse of Mars against Horizons. `collide`: elastic discs in a box; momentum and energy are conserved to rounding error. `roll`: the times of the rolling race for any shape, checked against the closed formula. `foucault`: a pendulum in a rotating frame; the precession rate equals Ω sin(latitude). `integrate-accel`: integrates a phone acceleration record; the check is the drift against the barometric height and a known lift travel.

**Sources.** Kleppner and Kolenkow, *An Introduction to Mechanics* (2nd edition, 2014); Morin, *Introduction to Classical Mechanics* (2008); French, *Newtonian Mechanics* (1971); Feynman, Leighton and Sands, *The Feynman Lectures on Physics*, volume 1 (1963).

**Lean.** Mathlib carries the calculus of every derivation: derivatives of trajectories, the work-energy theorem as the fundamental theorem of calculus, and energy conservation for a force that is a gradient. Physlib (formerly PhysLean) has point particles with centre of mass, kinetic energy and moment of inertia, rigid bodies with the moment of inertia of a solid sphere, the free particle and the vis-viva equation of orbital mechanics; its units library checks the dimensions of every displayed equation. The conic orbit of the Kepler problem is not yet in Physlib; a Lean box that derives it from the Binet equation is a contribution target of this volume.

**Links.** Math 3.0: math3:N1 (derivatives and integrals), math3:S23 (vectors), math3:N2 (multiple integrals for moments of inertia), math3:N4 (the equations of motion as ODEs). Opens: M2, E1, T1, A1, B1 and F5.

### M2 Oscillations and Waves

```yaml
code: M2
title: Oscillations and Waves
slug: oscillations-and-waves
shelf: M
level: undergraduate
year: 1
prereqs: [M1]
math3: [math3:A1]
pages: 360
physh: ["General Physics"]
status: planned
```

**Why read it.** Almost every system near equilibrium oscillates: a bridge, a guitar string, a molecule, the air in a bottle. In this volume you learn one method for all of them: write the small motions as a sum of normal modes. Then you let the number of oscillators grow and find waves. You measure each idea with your phone, which is a good microphone, speaker and accelerometer.

**Milestone.** The normal modes of N coupled oscillators found as the eigenvectors of a matrix, the limit N to infinity that gives the wave equation, and the dispersion relation of a real system (a slinky or a chain of masses) measured and compared with the prediction.

**Chapters.** 1 The simple harmonic oscillator: why does a mass on a spring keep its period when the swing gets smaller? The linear restoring force, phase, energy and the complex exponential. 2 Damping: why does a swing stop? Viscous damping, the three regimes and the quality factor Q, measured from a decay. 3 Driven oscillations and resonance: why did the Tacoma Narrows bridge and the Millennium Bridge move? The response curve, phase lag, power absorption and the width of a resonance. 4 Two coupled oscillators: why does energy pass back and forth between two pendulums tied by a string? Normal modes, beats and the eigenvalue problem. 5 Many coupled oscillators: what are the modes of a chain of N masses? The matrix method, symmetry and the dispersion relation of a lattice. 6 The wave equation: what happens when N becomes infinite? The continuum limit, the string, d'Alembert's solution and wave speed from tension and density. 7 Travelling waves and energy: what does a wave carry? Energy flow, intensity, impedance, and reflection and transmission at a join. 8 Standing waves and Fourier series: why does a guitar string have harmonics? Boundary conditions, modes of a string and of an air column, and the Fourier series of a plucked string. 9 Fourier analysis of signals: what is in the sound of a vowel? The spectrum, the uncertainty relation Δt Δf ≳ 1, and the discrete Fourier transform of a phone recording. 10 Dispersion: why does a pulse spread? Phase and group velocity, water waves and waves on a stiff string. 11 Waves in two and three dimensions: why does a drum not have harmonics? Membranes, spherical waves, the inverse square law and the Doppler effect. 12 Superposition and interference: why are there quiet spots near two speakers? Interference and diffraction of sound and water waves, as a bridge to E3 and Q1.

**Experiments.** Home labs: (1) a phone hung on a rubber band or spring, recorded by the phyphox spring experiment, with period against mass to find k; (2) the decay of a pendulum in air and in water, with Q from the envelope; (3) resonance of a wine glass or a bottle swept by the phyphox tone generator and recorded by a second phone; (4) two pendulums coupled by a string, with the beat period against the coupling, filmed and analysed in Tracker; (5) the dispersion relation of a slinky or of a chain of magnets, measured from pulse speed at several wavelengths; (6) standing waves on a string driven by a phone speaker, with frequency against the number of loops; (7) the speed of sound from the resonances of a tube half filled with water; (8) the Doppler shift of a phone beeping on a string swung in a circle (phyphox Doppler experiment); (9) the spectrum of a voice, a whistle and a guitar with the phyphox audio spectrum. Real data: the lateral motion of the London Millennium Bridge (Strogatz and colleagues, Nature 2005) and the film of the Tacoma Narrows bridge (1940); tide-gauge records from NOAA Tides and Currents, decomposed into tidal harmonics; ocean wave spectra from NOAA National Data Buoy Center buoys, used to test the deep-water dispersion relation.

**Simulations.** `damped`: the free oscillator with damping in the three regimes; the checks are the exact solution and the log decrement. `driven`: the driven oscillator; the checks are the exact steady response and the resonance width Δω = ω₀/Q. `chain`: N coupled masses, eigenvalues by the Jacobi method; the check is the exact formula ω_k = 2√(k/m) sin(kπ/2(N+1)). `string`: the wave equation by finite differences; d'Alembert's solution is reproduced and energy is conserved when the Courant number is at most 1. `join`: two strings joined at a point; the reflected and transmitted waves agree with the formulas and the energy is kept. `series`: the partial sums of Fourier series; the Gibbs overshoot tends to 0.0895 of the jump. `fourier`: the discrete Fourier transform of a recording; Parseval's identity holds, and a pure tone gives one peak at the right frequency. `packet`: a Gaussian wave packet in a dispersive medium; the centre moves at the group velocity. `doppler`: a moving source, compared with the measured shift.

**Sources.** French, *Vibrations and Waves* (1971); Crawford, *Waves*, Berkeley Physics Course volume 3 (1968); Georgi, *The Physics of Waves* (1993); King, *Vibrations and Waves* (2009).

**Lean.** Physlib has the classical harmonic oscillator in detail: its solutions from initial data, uniqueness, energy conservation, amplitude and phase, and periodicity; it also has the damped oscillator and the wave equation with harmonic waves. Mathlib has eigenvalues of symmetric matrices (the spectral theorem in finite dimension) and Fourier series on the circle with Parseval's identity. The normal modes of the chain are a target for a Lean box: the eigenvectors are sine vectors, and the proof is a trigonometric identity that Mathlib can check. Units are checked by Physlib's units library.

**Links.** Math 3.0: math3:A1 (eigenvalues for normal modes), math3:N4 (linear ODEs), math3:N8 (Fourier series, where the convergence is proved). Opens: M3, E3, Q1.

### M3 Analytical Mechanics

```yaml
code: M3
title: Analytical Mechanics
slug: analytical-mechanics
shelf: M
level: undergraduate
year: 2
prereqs: [M2, F4]
math3: [math3:N4, math3:A2]
pages: 460
physh: ["General Physics"]
status: planned
```

**Why read it.** Newton's laws work, but for a bead on a wire, a spinning top or a double pendulum they lead to long calculations with forces you do not care about. Lagrange and Hamilton give a better method: one scalar function and one principle. The same method is the language of quantum mechanics, field theory and general relativity, so this volume is the door to most of theoretical physics.

**Milestone.** Noether's theorem (each continuous symmetry of the Lagrangian gives a conserved quantity), and the solution of the Kepler problem by the Hamilton-Jacobi equation in action-angle variables, with the Runge-Lenz vector as the conserved quantity of its hidden symmetry.

**Chapters.** 1 Constraints and generalized coordinates: how do you describe a bead on a hoop without the force of the hoop? Degrees of freedom, holonomic constraints and d'Alembert's principle. 2 The Lagrangian: is there one equation for every mechanical system? The Euler-Lagrange equations from d'Alembert's principle, with worked systems. 3 Hamilton's principle: why does nature choose a path that makes the action stationary? The calculus of variations of F4 applied to mechanics. 4 Symmetry and conservation: why is momentum conserved? Cyclic coordinates and Noether's theorem for translations, rotations and time. 5 Central forces and scattering: how did Rutherford see the nucleus? The two-body problem, the effective potential, orbits and the classical cross section. 6 Small oscillations: what are the modes of a molecule? Linearization about equilibrium, the mass and stiffness matrices and normal coordinates. 7 Rigid bodies: why does a tennis racket flip when you spin it about its middle axis? The inertia tensor, Euler's equations, the intermediate-axis theorem and the free top. 8 Tops and gyroscopes: why does a top not fall? The heavy symmetric top with Euler angles, precession and nutation, and the precession of the Earth's axis. 9 Hamilton's equations: what is gained by trading velocities for momenta? The Legendre transform, phase space and Hamiltonian flow. 10 Poisson brackets and canonical transformations: which changes of variables keep Hamilton's equations? Generating functions, Poisson brackets and their link to the commutators of Q2. 11 Liouville's theorem: why does a cloud of states in phase space keep its volume? Liouville's theorem and its role in statistical mechanics (T1, T2). 12 The Hamilton-Jacobi equation: can a mechanical problem be solved by one partial differential equation? Separation of variables, action-angle variables and the Kepler problem. 13 Adiabatic invariants: why does a pendulum whose string is slowly shortened keep J = E/ω? Adiabatic invariance, and the old quantum theory as its use. 14 From particles to fields: what is the Lagrangian of a string? Lagrangian densities, the wave equation from an action, and the road to E4, R2 and H2.

**Experiments.** Home labs: (1) the tennis racket (intermediate-axis) effect with a phone thrown in the air, its rotation recorded by the phyphox gyroscope, with the flip time compared with Euler's equations; (2) a double pendulum made from two rulers and a bearing, filmed and tracked, compared with the Lagrangian equations at small and large angles; (3) a bead on a rotating hoop made from wire and a drill at low speed, showing the bifurcation of the equilibrium (with a safety box); (4) the precession of a toy gyroscope, with the precession rate against the spin rate measured by phone; (5) the Wilberforce pendulum built from a spring and a nut, showing exchange between two modes; (6) a pendulum whose string is pulled slowly through a hole, with E/ω measured to test the adiabatic invariant. Real data: the precession and nutation of the Earth's axis from the Earth orientation parameters of the IERS (International Earth Rotation and Reference Systems Service); the Geiger and Marsden scattering counts of 1913 (Philosophical Magazine) fitted with the Rutherford cross section; the perihelion advance of Mercury as published, split into the Newtonian part from the other planets and the part that R2 explains.

**Simulations.** `lagrange`: integrates the Euler-Lagrange equations of any system given by its Lagrangian, using automatic differentiation in Go; checks: energy is conserved for a time-independent Lagrangian, and the pendulum reproduces the exact elliptic-integral period. `rigidbody`: Euler's equations for a free body; the energy and |L| are conserved, and the intermediate axis is unstable with the predicted growth rate. `top`: the heavy symmetric top; the precession rate agrees with the gyroscopic limit. `scatter`: classical scattering by a central potential; the Rutherford cross section is reproduced for 1/r. `liouville`: a cloud of points in the phase space of a pendulum; the area is conserved to the accuracy of the symplectic integrator. `hamjac`: action-angle variables of the Kepler problem; the frequencies agree with Kepler's third law.

**Sources.** Goldstein, Poole and Safko, *Classical Mechanics* (3rd edition, 2002); Landau and Lifshitz, *Mechanics* (3rd edition, 1976); Taylor, *Classical Mechanics* (2005); José and Saletan, *Classical Dynamics: A Contemporary Approach* (1998).

**Lean.** Physlib has a good base here: the Euler-Lagrange equations and the first variation of a Lagrangian, the equivalence of Lagrangians that differ by a total derivative, Hamilton's equations and Poisson brackets, the simple pendulum (equilibria, the period formula with an elliptic integral, the small-angle limit), the coplanar double pendulum, rigid bodies with angular velocity and angular momentum, and scattering by a rigid sphere. Mathlib has the calculus of variations only in part. Lean boxes: the Euler-Lagrange equations from the stationary action for a one-dimensional system, Noether's theorem for a cyclic coordinate, and the Poisson-bracket form of Hamilton's equations. Liouville's theorem needs the divergence-free property of a Hamiltonian vector field, which Mathlib can state in coordinates.

**Links.** Math 3.0: math3:N17 (calculus of variations), math3:N4 (ODEs), math3:A1 and math3:A2 (the inertia tensor and normal modes), math3:C8 (classical mechanics, the mathematical treatment), math3:G16 (symplectic geometry, for the reader who wants the geometry). Opens: M4, M5, R2, A7.

### M4 Nonlinear Dynamics and Chaos

```yaml
code: M4
title: Nonlinear Dynamics and Chaos
slug: nonlinear-dynamics-and-chaos
shelf: M
level: undergraduate
year: 3
prereqs: [M3]
math3: [math3:N4]
pages: 400
physh: ["Nonlinear Dynamics"]
status: planned
```

**Why read it.** Linear physics gives clean answers, but most systems are nonlinear: a heart, a dripping tap, the weather. You learn how to understand such systems without solving them: by fixed points, phase portraits, bifurcations and attractors. Then you meet chaos, where a simple deterministic law gives behaviour that cannot be predicted far ahead, and you learn to measure it.

**Milestone.** The period-doubling route to chaos, with the Feigenbaum constant δ ≈ 4.669 computed from the logistic map and measured within its uncertainty in a real system (a driven diode circuit or Chua's circuit on a breadboard); and the largest Lyapunov exponent of the Lorenz system computed and compared with the published value of about 0.906.

**Chapters.** 1 Flows on a line: when does a population settle? Fixed points, stability and the picture of a one-dimensional flow. 2 Bifurcations: why does a buckling ruler snap to one side? Saddle-node, transcritical and pitchfork bifurcations, with hysteresis. 3 Flows in the plane: what can a two-variable system do? Linear classification, phase portraits, nullclines and conservative systems. 4 Limit cycles: why does a heart beat with its own rhythm? The van der Pol oscillator, the Poincaré-Bendixson theorem and relaxation oscillations. 5 Hopf bifurcations: how does a steady state start to oscillate? Supercritical and subcritical Hopf bifurcations, with chemical and electronic examples. 6 Synchronization: why do metronomes on a moving board tick together? Phase oscillators, the Adler equation and the Kuramoto model. 7 The driven pendulum and Poincaré sections: how do you see the motion of a three-dimensional flow? Stroboscopic maps, resonances and the onset of chaos. 8 One-dimensional maps: why does a simple rule give chaos? The logistic map, period doubling, windows and the Feigenbaum constants with their universality. 9 The Lorenz equations: what did Lorenz find in a model of convection? The strange attractor, sensitive dependence and the end of long-range weather prediction. 10 Measuring chaos: how chaotic is a system? Lyapunov exponents, fractal dimensions and entropy. 11 Chaos in data: can you find an attractor in a measured time series? Delay embedding (Takens), correlation dimension and its traps. 12 Hamiltonian chaos: what happens to chaos when energy is conserved? The standard map and the break-up of invariant curves, as a bridge to M8. 13 Chaos in the world: what does chaos limit, and what does it allow? Predictability of the weather and of the solar system, the control of chaos, and chaos in hearts and lasers.

**Experiments.** Home labs: (1) Chua's circuit on a breadboard with an op-amp, a few resistors and capacitors, read by an Arduino or an ESP32, with the double-scroll attractor and the period-doubling cascade as one resistor changes; (2) a driven RL-diode circuit swept by a phone tone generator, with period doubling seen on the sound card; (3) five metronomes on a board on two cans, filmed, with the phases extracted to show synchronization; (4) a dripping tap timed by a microphone, with the return map of the drip intervals; (5) a magnetic pendulum over three magnets, showing fractal basin boundaries; (6) a double pendulum tracked by video, with the separation of two nearby releases growing exponentially. Real data: Libchaber and Maurer's period-doubling measurements in Rayleigh-Bénard convection in liquid helium (1982) and the published Feigenbaum ratios; the international sunspot number series (SILSO, Royal Observatory of Belgium), tested for low-dimensional chaos and shown not to have it; the London Millennium Bridge crowd synchrony data (Strogatz and colleagues, Nature 2005).

**Simulations.** `bifurcate`: bifurcation diagrams of one-dimensional flows and maps; the logistic map gives δ = 4.6692 to five digits. `phase`: phase portraits with nullclines; the van der Pol period at large damping agrees with the relaxation formula. `kuramoto`: N phase oscillators; the critical coupling agrees with K_c = 2/(π g(0)). `poincare`: sections of the driven pendulum and the Hénon map. `lorenz`: the Lorenz system by an adaptive Runge-Kutta method; the largest Lyapunov exponent is 0.906 to two digits, by the Benettin method. `embed`: delay embedding and correlation dimension; it gives about 2.05 for the Lorenz attractor and fails, as it should, on coloured noise.

**Sources.** Strogatz, *Nonlinear Dynamics and Chaos* (2nd edition, 2015); Ott, *Chaos in Dynamical Systems* (2nd edition, 2002); Pikovsky, Rosenblum and Kurths, *Synchronization* (2001); Kantz and Schreiber, *Nonlinear Time Series Analysis* (2nd edition, 2004).

**Lean.** Mathlib has the existence and uniqueness of solutions of ODEs (Picard-Lindelöf), Gronwall's inequality and the basics of dynamical systems (fixed points, periodic points, omega-limit sets). Lean boxes: the stability of a fixed point from the sign of the derivative, the period-2 orbit of the logistic map and its birth at r = 3. The Poincaré-Bendixson theorem, Lyapunov exponents of the Lorenz system and the Feigenbaum constant are beyond present support; the existence of the Lorenz attractor was proved by a computer-assisted proof (Tucker, 1999) that is not formalized.

**Links.** Math 3.0: math3:N4 (ODEs), math3:N10 (dynamical systems, where the theorems are proved), math3:N16 (ergodic theory, for invariant measures). Opens: M8, M9, M10.

### M5 Fluid Mechanics

```yaml
code: M5
title: Fluid Mechanics
slug: fluid-mechanics
shelf: M
level: undergraduate
year: 3
prereqs: [M3, F1]
math3: [math3:N2, math3:N5]
pages: 450
physh: ["Fluid Dynamics"]
status: planned
```

**Why read it.** Air and water move around you all the time: in your blood, in the weather, around a ball or a plane. Their motion obeys one set of equations, which are hard to solve but easy to state. You learn to derive them, to solve them in the cases that can be solved, and to use dimensional analysis and experiment where they cannot. You also learn why a golf ball has dimples.

**Milestone.** The Navier-Stokes equations derived from conservation of mass and momentum and solved exactly for pipe flow (Hagen-Poiseuille); and the measured drag coefficient of a sphere explained over its full range of Reynolds number, from Stokes's law through the boundary layer to the drag crisis.

**Chapters.** 1 Fluids at rest: why does a dam get thicker at the bottom? Pressure, hydrostatics, buoyancy and the atmosphere. 2 Describing flow: how do you follow a fluid that is everywhere at once? Eulerian and Lagrangian views, streamlines, the material derivative and the continuum hypothesis. 3 Conservation laws: what equations does an ideal fluid obey? Continuity and the Euler equations, with Bernoulli's theorem and its correct and incorrect uses. 4 Vorticity: why does a smoke ring keep its shape? Vorticity, circulation, Kelvin's theorem and vortex lines. 5 Potential flow and lift: why does a wing lift? Complex potentials, flow past a cylinder, d'Alembert's paradox and the Kutta-Joukowski theorem. 6 Viscosity and the Navier-Stokes equations: why does honey flow slowly? The stress tensor of a Newtonian fluid and exact solutions: Couette, Poiseuille and the Stokes layer. 7 Similarity: how can a model ship in a tank predict a real ship? The Reynolds, Froude and Mach numbers, recalled from F1 and used for flows. 8 Slow flow: how does a bacterium swim? Stokes flow, Stokes drag, reversibility and the scallop theorem. 9 Boundary layers: why does viscosity matter even at high speed? Prandtl's boundary layer, the Blasius solution and separation. 10 Instabilities: why do clouds form rolls and waves? Kelvin-Helmholtz, Rayleigh-Taylor and the onset of Rayleigh-Bénard convection by linear stability. 11 Water waves: why do ocean swells arrive before a storm? Surface waves, the dispersion relation, deep and shallow water, and capillary waves. 12 Turbulence, a first look: why does pipe flow become irregular? Reynolds's experiment, the friction factor, the Moody diagram and Kolmogorov's scaling, with the full theory in M11. 13 Compressible flow: what is a shock wave? Sound in a fluid, the Mach cone, shocks and the de Laval nozzle, as a bridge to M6.

**Experiments.** Home labs: (1) Torricelli's law from a bottle with a hole, the water level filmed against time and fitted; (2) the viscosity of honey or syrup from the terminal speed of falling steel balls in a tall jar (Stokes's law), with the wall correction; (3) Reynolds's experiment in a transparent tube from a hardware shop with food dye, with the critical flow rate for transition; (4) the hydraulic jump in a kitchen sink, with the jump radius against flow rate; (5) a phone barometer on a bicycle or in a car through a hill, as a test of hydrostatics; (6) vortex shedding behind a stick pulled through a bath with floating pepper, with the Strouhal number from video; (7) water waves in a long tray, with phase speed against depth and wavelength; (8) the terminal speed of a smooth ball and a golf ball dropped from a height, filmed. Real data: Reynolds's 1883 paper (Philosophical Transactions) with his critical speeds; Nikuradse's 1933 friction measurements for rough pipes, plotted as the Moody diagram; published drag-coefficient data for spheres; ocean swell arrival times from NOAA buoys, used to locate a distant storm with the dispersion relation; Kármán vortex streets behind islands in satellite images (NASA Worldview).

**Simulations.** `poiseuille`: steady flow in a pipe by finite differences; the parabolic profile is reproduced to second order in the grid. `potential`: complex-potential flows; the lift equals the Kutta-Joukowski value. `blasius`: the Blasius equation by shooting; the wall shear coefficient is 0.332. `cavity`: the two-dimensional lid-driven cavity by a vorticity-stream function method; the result matches the benchmark of Ghia, Ghia and Shin (1982). `stability`: the critical Rayleigh number for convection between two plates; it gives 1708 for rigid walls. `waves`: the linear dispersion of surface waves; it locates a storm from synthetic swell arrival times and then from buoy data.

**Sources.** Acheson, *Elementary Fluid Dynamics* (1990); Kundu, Cohen and Dowling, *Fluid Mechanics* (6th edition, 2015); Tritton, *Physical Fluid Dynamics* (2nd edition, 1988); Faber, *Fluid Dynamics for Physicists* (1995).

**Lean.** Physlib has a fluid dynamics module: fluid flows with the continuity equation, incompressible flow, the momentum equation of a Cauchy continuum, the Euler and Navier-Stokes equations for a Newtonian fluid, and Bernoulli's theorem for an isentropic flow. Lean boxes can derive Bernoulli's theorem along a streamline and check the Poiseuille profile as an exact solution. Existence and smoothness of solutions of the three-dimensional Navier-Stokes equations is an open problem (a Millennium Prize problem), so nothing beyond exact solutions can be checked. Units of every equation are checked by the units library.

**Links.** Math 3.0: math3:N2 (vector calculus), math3:N5 (complex potentials), math3:N9 (PDEs), math3:C18 (continuum mechanics and fields), math3:N30 (mathematical fluid dynamics, for the open problems). Opens: M6, M7, M10, T3, A9, B4, B6.

### M6 Acoustics

```yaml
code: M6
title: Acoustics
slug: acoustics
shelf: M
level: undergraduate
year: 4
prereqs: [M5]
math3: []
pages: 360
physh: ["Fluid Dynamics", "Interdisciplinary Physics"]
status: planned
```

**Why read it.** Sound is a small wave in a fluid, and its physics reaches from concert halls and violins to ultrasound scans, sonar and the sonic boom. With the fluid equations of M5 you can derive all of it. You also have a good acoustics lab in your pocket: a phone has a microphone, a speaker and the software to analyse what they record.

**Milestone.** The acoustic wave equation, derived from the linearized fluid equations and solved for pipes, horns, Helmholtz resonators and rooms; and Sabine's reverberation formula tested on a room that you measure yourself.

**Chapters.** 1 Sound in a fluid: what is a sound wave? The linear acoustic equations from M5, the speed of sound in gases and liquids, and acoustic energy. 2 Plane waves and impedance: why does sound bounce off a wall? Specific impedance, reflection and transmission, intensity and the decibel. 3 Radiation: why does a small speaker give little bass? Monopoles, dipoles, the baffled piston and the directivity of sources. 4 Pipes and horns: why does a flute have a different sound from a clarinet? Open and closed pipes, end corrections, the input impedance and the Webster horn equation. 5 Resonators: why does a bottle hum? The Helmholtz resonator and acoustic filters. 6 Vibrating solids: why does a bell ring with odd overtones? Strings, bars and plates, Chladni figures and the coupling of a soundboard to air. 7 Musical acoustics: why does a violin sound like a violin? Bowed strings, reed instruments and the voice as a source and filter. 8 Room acoustics: why does a cathedral echo? Room modes, the statistical theory of reverberation and Sabine's formula. 9 Hearing: how does the ear measure frequency and loudness? The physics of the cochlea, loudness and masking (with the biology left to B3). 10 Sound outdoors and in the sea: why does sound travel far on a cold night? Refraction by temperature and wind, and the SOFAR channel of the ocean. 11 Ultrasound: how does a scanner see a baby? Transducers, attenuation, pulse-echo imaging and the Doppler measurement of blood flow, as a bridge to B5. 12 Nonlinear acoustics: why does a jet make a crack and a plane a boom? Wave steepening, shocks, the sonic boom and acoustic levitation.

**Experiments.** Home labs: (1) the speed of sound with two phones and the phyphox acoustic stopwatch over a measured distance, against air temperature; (2) the resonances of a cardboard tube, open and closed, with the end correction; (3) a bottle as a Helmholtz resonator, with the frequency against the volume of water added; (4) Chladni figures on a metal plate driven by a speaker and a phone amplifier, with sand; (5) the reverberation time of a bathroom, a bedroom and a stairwell from a hand clap recorded by phyphox, compared with Sabine's formula from measured areas and published absorption coefficients; (6) the spectrum of a voice singing different vowels, showing the formants; (7) the directivity of a phone speaker measured with a second phone on a protractor; (8) an ultrasonic range finder (HC-SR04) on an Arduino, calibrated against a tape. Safety box: no loud sound near the ears, no hearing tests at high level. Real data: Sabine's measurements of reverberation (Collected Papers on Acoustics, 1922); room impulse responses from the OpenAIR library (University of York); hydrophone records of the ocean (NOAA Pacific Marine Environmental Laboratory acoustics data, where public), used to show the SOFAR channel.

**Simulations.** `pipe`: input impedance of a pipe or horn by the transfer-matrix method; the resonances of a cylinder agree with the closed formula. `room`: the modes of a rectangular room and a ray-tracing model of reverberation; the decay time agrees with Sabine and Eyring formulas. `plate`: Chladni modes of a square plate by finite differences; the patterns match the photographs of lab 4. `refract`: sound rays in a layered atmosphere and ocean; the SOFAR channel traps rays as predicted. `steepen`: nonlinear steepening of a plane wave by the inviscid Burgers equation; the shock forms at the predicted distance. `spectrogram`: short-time Fourier transform of a recording.

**Sources.** Kinsler, Frey, Coppens and Sanders, *Fundamentals of Acoustics* (4th edition, 2000); Morse and Ingard, *Theoretical Acoustics* (1968); Fletcher and Rossing, *The Physics of Musical Instruments* (2nd edition, 1998); Pierce, *Acoustics: An Introduction to Its Physical Principles and Applications* (3rd edition, 2019).

**Lean.** Physlib states the wave equation and harmonic waves, and its fluid module states the Euler equations from which the linear acoustic equations follow. Lean boxes: the linearization step, and the modes of a rectangular room as separable solutions. Room acoustics, hearing and ultrasound are statistical or empirical, so they have little support; the units of each equation are checked.

**Links.** Math 3.0: math3:N9 (the wave equation), math3:C6 (signal processing), math3:N8 (Fourier analysis). Opens: B5 (medical ultrasound), and gives the acoustic background for M7, M10 and B10.

## Graduate

### M7 Continuum Mechanics and Elasticity

```yaml
code: M7
title: Continuum Mechanics and Elasticity
slug: continuum-mechanics-and-elasticity
shelf: M
level: graduate
prereqs: [M5]
math3: []
pages: 450
physh: ["Condensed Matter, Materials & Applied Physics", "Polymers & Soft Matter"]
status: planned
state: 2026-12
```

**Why read it.** Solids and complex fluids bend, break, flow and wrinkle. One theory describes them all: the mechanics of continua, with stress, strain and a constitutive law. You learn the theory in its general, nonlinear form, then use it for the questions of current research: why a sheet wrinkles, how a crack runs, how earthquake waves travel and how a metamaterial can have properties that no ordinary solid has.

**Milestone.** From one framework (kinematics of large deformation, balance laws and constitutive laws), three classical results: the speeds of longitudinal and transverse elastic waves, Euler's buckling load, and Griffith's criterion for fracture; each compared with measured data.

**Chapters.** 1 Kinematics of deformation: how do you describe a body that bends and stretches? Deformation gradient, strain tensors and their small-strain limit. 2 Stress and balance laws: what are the forces inside a body? The Cauchy stress tensor, the balance of momentum and angular momentum, and the Piola stresses. 3 Constitutive laws and thermodynamics: what decides how a material responds? Frame indifference, material symmetry and the second law as a constraint. 4 Linear elasticity: how stiff is a solid? Hooke's law for isotropic and anisotropic crystals, the Lamé constants and the Navier equations. 5 Elastic waves: how does an earthquake reach you? Longitudinal, transverse, Rayleigh and Love waves, and their speeds from the moduli. 6 Rods, beams and plates: why is an I-beam shaped like an I? Bending, torsion and the plate equations. 7 Stability and buckling: when does a column fail? Euler buckling, post-buckling and the snap-through of a shell. 8 Thin sheets: why does a stretched plastic sheet wrinkle? Wrinkling, crumpling and the scaling laws of Cerda and Mahadevan. 9 Contact and friction: how large is the contact between two balls? Hertz contact, adhesion and the physics of friction. 10 Fracture: why does glass break at a stress far below its ideal strength? Griffith's energy balance, stress intensity and dynamic cracks. 11 Plasticity: why does a paper clip stay bent? Yield criteria, dislocations as the micro-origin, and hardening. 12 Viscoelasticity and rheology: is silly putty a solid or a liquid? Linear viscoelastic models, non-Newtonian fluids, yield-stress fluids and the rheometer. 13 Nonlinear elasticity of soft materials: how does rubber stretch to many times its length? Neo-Hookean and Mooney-Rivlin models, and gels. 14 Mechanical metamaterials: can a solid get thicker when stretched? Auxetic structures, topological mechanics and odd elasticity.

**Experiments.** Experiments of the field: Euler buckling of rods and the post-buckling shape measured by digital image correlation; Griffith's original experiments on glass fibres (1921); Hertz contact measured by the contact radius of a glass lens on glass; wrinkling of a thin film on an elastic substrate; rheometry of cornstarch suspensions and the shear thickening that they show; auxetic foams. Open data: computed elastic tensors of thousands of crystals in the Materials Project (de Jong and colleagues, Scientific Data 2015), compared with measured wave speeds; seismic records from the EarthScope Consortium (formerly IRIS) data services, used to measure P-wave and S-wave speeds and the elastic moduli of the crust; the NIST Standard Reference Materials for elastic moduli. A home extension for the self-learner: buckling of spaghetti, and wrinkles on a stretched cling film, measured by phone camera.

**Simulations.** `fem2d`: linear elasticity in two dimensions by the finite element method; the plate with a hole reproduces the stress concentration factor 3. `waves`: elastic waves in a half-space; the Rayleigh wave speed agrees with the root of the Rayleigh equation. `buckle`: buckling of an elastica by continuation; the first critical load is Euler's value, and the post-buckled shape agrees with the elliptic-integral solution. `crack`: a lattice-spring model of a brittle plate; the critical stress scales as the inverse square root of the crack length (Griffith). `viscoelastic`: creep and relaxation of standard linear solids, fitted to rheometer data. `metamaterial`: a rotating-squares lattice; the Poisson ratio approaches minus one as predicted.

**Recent research.** Mechanical metamaterials became a field of their own after 2010: flexible metamaterials and their design rules (review by Bertoldi, Vitelli, Christensen and van Hecke, Nature Reviews Materials 2017), and topological mechanics, which began with topological boundary modes in isostatic lattices (Kane and Lubensky, Nature Physics 2014). Odd elasticity (Scheibner and colleagues, Nature Physics 2020) describes active solids whose moduli break the symmetry that passive solids must have; it links this volume to active matter (T10). Open problems: a predictive theory of friction from the atomic scale, the selection of crack paths in three dimensions, the plasticity of amorphous solids (with C16), and the design of materials by inverse methods and machine learning.

**Sources.** Landau and Lifshitz, *Theory of Elasticity* (3rd edition, 1986); Gurtin, Fried and Anand, *The Mechanics and Thermodynamics of Continua* (2010); Audoly and Pomeau, *Elasticity and Geometry* (2010); Lautrup, *Physics of Continuous Matter* (2nd edition, 2011).

**Lean.** Physlib's fluid module has the Cauchy momentum equation for a continuum with body forces, which is the balance law of chapter 2; elasticity itself is not yet in Physlib. Mathlib has tensors on finite-dimensional spaces, the polar decomposition of matrices only in part, and the calculus needed for small strains. Lean boxes: the symmetry of the stress tensor from the balance of angular momentum, and the wave speeds as eigenvalues of the acoustic tensor of an isotropic solid. Fracture, plasticity and metamaterials have little support, because their models are not yet stated in a library.

**Links.** Math 3.0: math3:C18 (continuum mechanics and fields), math3:C10 (numerical PDE for finite elements), math3:N17 (calculus of variations for elastic energies), math3:C41 (mathematics of materials). Opens: M11, B10; recalled by C4, C16 and B4.

### M8 Hamiltonian Dynamics and Integrable Systems

```yaml
code: M8
title: Hamiltonian Dynamics and Integrable Systems
slug: hamiltonian-dynamics-and-integrable-systems
shelf: M
level: graduate
prereqs: [M4]
math3: [math3:G16]
pages: 420
physh: ["Nonlinear Dynamics", "General Physics"]
status: planned
state: 2026-12
```

**Why read it.** The planets, the particles in an accelerator and the stars in a galaxy obey Hamilton's equations. Some such systems are integrable and can be solved for all time; most are not, and their phase space mixes regular islands with chaotic seas. This volume gives you the geometry and the theorems that describe both, and the numerical tools that respect the geometry.

**Milestone.** The Liouville-Arnold theorem (an integrable system moves on invariant tori with action-angle variables), and the KAM theorem (most of these tori survive a small perturbation), with the break-up of the last invariant curve of the standard map computed and compared with Greene's value of the critical parameter, about 0.9716.

**Chapters.** 1 Symplectic geometry for mechanics: why does phase space have a geometry? Symplectic forms, Hamiltonian vector fields and Darboux coordinates, recalled from math3:G16. 2 Symmetry and reduction: how do symmetries reduce a problem? Momentum maps, Marsden-Weinstein reduction and the rigid body as an example. 3 Integrability: when can a system be solved? The Liouville-Arnold theorem, action-angle variables and examples: the Kepler problem, the spherical pendulum and the Euler and Lagrange tops. 4 Lax pairs: is there a method to find conserved quantities? Lax pairs, the Toda lattice and the Calogero-Moser system. 5 Perturbation theory: what happens when an integrable system is perturbed? Canonical perturbation theory, small divisors and Birkhoff normal forms. 6 The KAM theorem: do the tori survive? The statement, the idea of the proof by Newton iteration, and the Diophantine condition. 7 Twist maps: what does a perturbed torus look like in a section? The standard map, the Poincaré-Birkhoff theorem, Aubry-Mather sets and Greene's criterion. 8 Global chaos and transport: how does a particle wander? Resonance overlap (Chirikov), Arnold diffusion and Nekhoroshev stability. 9 Adiabatic theory and geometric phases: what does a slow cycle leave behind? Adiabatic invariants revisited, the Hannay angle and its quantum partner, Berry's phase. 10 Billiards: why do some billiards mix and others not? Integrable, mixed and chaotic billiards, and ergodicity. 11 Geometric integration: how can a computer follow an orbit for a billion steps? Symplectic integrators, backward error analysis and the shadow Hamiltonian. 12 Infinite-dimensional systems: are some wave equations integrable? The KdV equation as a Hamiltonian system, as a bridge to M10. 13 Applications: what keeps beams in an accelerator and stars in a galaxy? Dynamic aperture in storage rings (E9), the Hénon-Heiles model of galactic orbits (A7) and the stability of the solar system (M9).

**Experiments.** Experiments of the field: the Hénon-Heiles study of stellar orbits (1964) reproduced from its paper; the dynamic aperture measured in storage rings and compared with tracking codes; microwave billiard experiments, which test the classical dynamics of billiards through wave spectra; the Kirkwood gaps in the asteroid belt as resonances, from the orbital elements of the Minor Planet Center; the rings of Saturn and their resonances with the moons, from Cassini data in the NASA Planetary Data System. Open data: the Minor Planet Center orbit catalogue (MPCORB), used to draw the histogram of semi-major axes and locate the gaps at the 3:1, 5:2 and 2:1 resonances with Jupiter.

**Simulations.** `standardmap`: phase portraits of the standard map; the critical parameter from Greene's residue method agrees with 0.9716. `toda`: the Toda lattice integrated symplectically; the eigenvalues of the Lax matrix stay constant to rounding error. `kepler-aa`: action-angle variables of the Kepler problem; the frequencies are degenerate, as the hidden symmetry predicts. `henonheiles`: surfaces of section at several energies; the fraction of chaotic orbits rises as in the 1964 paper. `billiard`: stadium and circular billiards; the stadium has positive Lyapunov exponent and the circle zero. `integrators`: Euler, Runge-Kutta and symplectic leapfrog on the Kepler problem over a million orbits; only the symplectic method keeps the energy error bounded, as backward error analysis predicts. `kirkwood`: a histogram of asteroid semi-major axes from MPCORB, with the resonance positions from Kepler's third law.

**Recent research.** Generalized hydrodynamics (Castro-Alvaredo, Doyon and Yoshimura, and Bertini, Collura, De Nardis and Fagotti, both Physical Review Letters 2016) describes the large-scale dynamics of integrable systems, classical and quantum, and has been tested in cold-atom experiments. Many new periodic orbits of the three-body problem have been found by numerical search, starting with thirteen new families by Šuvakov and Dmitrašinović (Physical Review Letters 2013). Computer-assisted proofs now establish KAM tori and periodic orbits in concrete systems. Open problems: the generic presence and speed of Arnold diffusion in systems with more than two degrees of freedom, and the long-term stability of the solar system beyond what numerical integration shows (M9).

**Sources.** Arnold, *Mathematical Methods of Classical Mechanics* (2nd edition, 1989); Lichtenberg and Lieberman, *Regular and Chaotic Dynamics* (2nd edition, 1992); Babelon, Bernard and Talon, *Introduction to Classical Integrable Systems* (2003); Hairer, Lubich and Wanner, *Geometric Numerical Integration* (2nd edition, 2006).

**Lean.** Physlib has Hamilton's equations, Poisson brackets and phase space; Mathlib has manifolds and differential forms only in part, and no symplectic geometry library yet. Lean boxes: conservation of the Lax spectrum (the derivative of tr Lᵏ is zero), the symplectic property of the leapfrog map in coordinates, and the area preservation of the standard map. The Liouville-Arnold and KAM theorems are beyond present support; KAM is a long-term formalization target.

**Links.** Math 3.0: math3:G16 (symplectic geometry), math3:N10 and math3:N27 (dynamical systems), math3:N16 (ergodic theory), math3:C8 (classical mechanics). Recalled by M9, M10, A7 and E9.

### M9 Celestial Mechanics and Astrodynamics

```yaml
code: M9
title: Celestial Mechanics and Astrodynamics
slug: celestial-mechanics-and-astrodynamics
shelf: M
level: graduate
prereqs: [M4]
math3: []
pages: 400
physh: ["Gravitation, Cosmology & Astrophysics", "Nonlinear Dynamics"]
status: planned
state: 2026-12
```

**Why read it.** Celestial mechanics is the oldest exact science, and it is still active: spacecraft fly to asteroids, telescopes find new interstellar visitors, and planetary defence asks whether an asteroid will hit the Earth. You learn the classical theory of orbits and their perturbations, and you use it as working astrodynamicists do: to fit an orbit to real observations and to plan a trajectory.

**Milestone.** The orbit of a minor body determined from real astrometric observations by the method of Gauss and refined by least squares, with the prediction checked against later positions; and the change in the orbital period of Dimorphos caused by the DART impact reproduced from the momentum transfer.

**Chapters.** 1 The two-body problem revisited: what are the six numbers of an orbit? Orbital elements, Kepler's equation and its solution, and coordinate frames. 2 Orbit determination: how do you find an orbit from three points on the sky? The methods of Laplace and Gauss, and the least-squares refinement used today. 3 Transfers and manoeuvres: how do you get to Mars with the least fuel? Hohmann and bi-elliptic transfers, Lambert's problem and porkchop plots. 4 Gravity assists: how did Voyager reach Neptune? Patched conics and the slingshot in the frame of the planet. 5 The restricted three-body problem: where can a spacecraft park? The Jacobi integral, zero-velocity curves, the Lagrange points and their stability. 6 Halo orbits and manifolds: why does JWST orbit an empty point? Periodic orbits about L1 and L2 and the invariant manifolds that connect them. 7 Perturbation theory: how do the planets disturb each other? Lagrange's planetary equations, secular theory and the Laplace-Lagrange solution. 8 Resonances: why are there gaps in the asteroid belt? Mean-motion resonances, the Kirkwood gaps and resonance capture. 9 The Kozai-Lidov effect: why are some comet orbits so eccentric? Exchange of eccentricity and inclination in hierarchical triples. 10 Tides: why does the Moon move away from the Earth? Tidal forces, tidal friction, tidal locking and the history of the Earth-Moon system. 11 Non-gravitational forces: why does a small asteroid drift? Radiation pressure, the Yarkovsky and YORP effects, and comet outgassing. 12 Chaos in the solar system: is the solar system stable? Lyapunov times of the planets and the chance that Mercury's orbit becomes unstable. 13 Exoplanet dynamics: how do you weigh a planet you cannot see? Radial velocities, transit timing variations and resonant chains. 14 Planetary defence: can a spacecraft move an asteroid? Impact probabilities, keyholes, the DART test and the Hera survey.

**Experiments.** Experiments and observations of the field, with open data: astrometric observations of asteroids from the Minor Planet Center, used for orbit determination; ephemerides from JPL Horizons and the JPL Small-Body Database; the DART impact on Dimorphos on 26 September 2022 and the measured change in its orbital period of about 33 minutes (Thomas and colleagues, Nature 2023), with the light curves of that paper; Gaia astrometry (Data Release 3, 2022; Data Release 4, released on 2 December 2026) for asteroid orbits and stellar perturbers; satellite orbital elements from CelesTrak, used to see the drag and the oblateness precession of low orbits; the NASA Exoplanet Archive and Kepler transit times for transit timing variations; lunar laser ranging results for the recession of the Moon. A self-learner can also take astrometric images of a bright asteroid with a small telescope or a remote telescope network and submit positions in the Minor Planet Center format.

**Simulations.** `kepler`: Kepler's equation by Newton's method and orbit propagation; positions agree with Horizons to the accuracy of two-body motion. `gauss`: orbit determination from three observations and least-squares refinement; it recovers a known asteroid from MPC data. `lambert`: Lambert solver and porkchop plots for Earth to Mars; the minimum energy launch windows recur every 26 months. `cr3bp`: the restricted three-body problem; the Jacobi constant is conserved, and the Lagrange points and the L2 halo orbit are computed by differential correction. `secular`: the Laplace-Lagrange secular solution for Jupiter and Saturn, checked against numerical integration. `nbody`: a symplectic (Wisdom-Holman) integrator for the solar system; it reproduces the Lyapunov time of the inner planets of about 5 million years within its spread. `dart`: momentum transfer with the ejecta enhancement factor β; the period change matches the measured 33 minutes for the published β.

**Recent research.** DART (NASA) struck Dimorphos on 26 September 2022 and shortened its orbital period by 33.0 ± 1.0 minutes (3σ), far more than the direct momentum of the spacecraft gives, which shows that the ejecta carried much of the momentum (Thomas and colleagues, and Cheng and colleagues, Nature 2023). ESA's Hera spacecraft, launched in October 2024, reached the Didymos system in November 2026 to measure the mass of Dimorphos and the crater. The asteroid 2024 YR4 had a peak impact probability with the Earth of about 3 percent in February 2025, which further observations removed; JWST observations in 2026 then ruled out an impact on the Moon in 2032. Laskar and Gastineau (Nature 2009) found that Mercury's orbit becomes unstable within 5 billion years in about 1 percent of solutions. Batygin and Brown (Astronomical Journal 2016) proposed a distant ninth planet from the clustering of distant trans-Neptunian orbits; it has not been found. Interstellar objects: 1I/'Oumuamua (2017), 2I/Borisov (2019) and 3I/ATLAS (2025). The Vera C. Rubin Observatory began its Legacy Survey of Space and Time in 2026 and will find many new small bodies. Open problems: the origin of the orbital architecture of the solar system, and the reliability of long-term predictions for chaotic orbits.

**Sources.** Murray and Dermott, *Solar System Dynamics* (1999); Curtis, *Orbital Mechanics for Engineering Students* (4th edition, 2020); Danby, *Fundamentals of Celestial Mechanics* (2nd edition, 1988); Milani and Gronchi, *Theory of Orbit Determination* (2010).

**Lean.** Physlib has the vis-viva equation. Mathlib has the calculus to derive Kepler's equation and the conservation of the Jacobi integral. Lean boxes: the Jacobi integral as a conserved quantity, the position of the collinear Lagrange points as roots of a quintic (existence by the intermediate value theorem), and the formula of the Hohmann transfer. Orbit determination and long-term stability are numerical and statistical, so they have little support.

**Links.** Math 3.0: math3:C43 (celestial mechanics), math3:N10 (dynamical systems), math3:C1 (numerical analysis), math3:P2 (statistics for orbit fitting). Recalled by A7 and A9.

### M10 Nonlinear Waves and Solitons

```yaml
code: M10
title: Nonlinear Waves and Solitons
slug: nonlinear-waves-and-solitons
shelf: M
level: graduate
prereqs: [M4, M5]
math3: []
pages: 400
physh: ["Nonlinear Dynamics", "Fluid Dynamics", "Atomic, Molecular & Optical"]
status: planned
state: 2026-12
```

**Why read it.** In 1834 John Scott Russell followed a single wave along a canal on horseback. Such solitary waves keep their shape because nonlinearity and dispersion balance. The same equations describe water waves, light in optical fibres, plasmas and cold atoms. This volume teaches you the few universal nonlinear wave equations, the exact methods that solve some of them, and the experiments in which solitons, shocks and rogue waves are seen.

**Milestone.** The Korteweg-de Vries equation derived for shallow water and solved by the inverse scattering transform, with the number and heights of the solitons that emerge from an initial hump predicted and checked in a wave tank; and the Peregrine soliton of the nonlinear Schrödinger equation as a model of a rogue wave, compared with its observation in optical fibres and in a wave tank.

**Chapters.** 1 Nonlinear and dispersive: why do some waves steepen and others spread? Burgers' equation, characteristics, shock formation and dispersion. 2 Universal equations: why do the same equations appear in water, light and plasma? Multiple-scale derivations of the KdV, nonlinear Schrödinger (NLS) and sine-Gordon equations. 3 Solitary waves and solitons: what makes a wave keep its shape? Travelling-wave solutions and the collision experiments of Zabusky and Kruskal. 4 The FPUT problem: why did energy not spread in the first computer experiment? The Fermi-Pasta-Ulam-Tsingou recurrence and its explanation by solitons. 5 Inverse scattering: how can a nonlinear equation be solved exactly? Lax pairs and the inverse scattering transform for KdV. 6 Integrable equations: which equations can be solved this way? NLS, sine-Gordon, the Toda lattice, conserved quantities and Bäcklund transformations. 7 Modulation theory: how do wave trains change slowly? Whitham's averaged Lagrangian and modulation equations. 8 Dispersive shock waves: what replaces a shock when there is no viscosity? Undular bores, the Gurevich-Pitaevskii problem and the Severn bore. 9 Modulational instability and rogue waves: why do giant waves appear in a calm sea? The Benjamin-Feir instability, breathers and the Peregrine soliton. 10 Solitons in optics: how can a light pulse travel without spreading? Fibre solitons, soliton lasers and dissipative Kerr solitons in microresonators. 11 Solitons in matter: what are dark solitons and vortices in a condensate? Solitons in Bose-Einstein condensates, plasma ion-acoustic solitons and topological kinks. 12 Tsunamis and internal waves: how does a wave cross an ocean? Shallow-water equations, run-up and large internal solitary waves in the sea. 13 Soliton gases and integrable turbulence: what happens with many solitons? Kinetic theory of soliton gases and the statistics of random integrable waves.

**Experiments.** Experiments of the field: Russell's canal observations (1844 report to the British Association); Zabusky and Kruskal's numerical experiment (1965); the observation of optical solitons in fibres (Mollenauer, Stolen and Gordon, 1980); the Peregrine soliton in an optical fibre (Kibler and colleagues, Nature Physics 2010) and in a water tank (Chabchoub, Hoffmann and Akhmediev, Physical Review Letters 2011); optical rogue waves (Solli and colleagues, Nature 2007); the Draupner wave recorded at a North Sea platform on 1 January 1995, from its published record; temporal dissipative solitons in microresonators (Herr and colleagues, Nature Photonics 2014). Open data: tsunami records from NOAA DART deep-ocean buoys (National Data Buoy Center), used to test the shallow-water speed and the dispersion of a tsunami. A self-learner can generate solitons in a long rain gutter filled with water and filmed from the side, and measure speed against height.

**Simulations.** `burgers`: shock formation in Burgers' equation; the shock time agrees with the characteristics. `kdv`: KdV by a pseudospectral method; two solitons collide and keep their shapes with the predicted phase shift. `fput`: the FPUT chain; the energy returns to the first mode near the published recurrence time. `ist`: the direct scattering problem for a KdV initial condition; the eigenvalues predict the heights of the emerging solitons, checked against `kdv`. `nls`: split-step Fourier for NLS; modulational instability grows at the predicted rate, and the Peregrine solution is reproduced. `whitham`: a dispersive shock wave from a step; the edge speeds agree with Whitham modulation theory. `tsunami`: shallow-water propagation over real bathymetry, compared with DART buoy arrival times.

**Recent research.** Rogue waves became a laboratory subject after the observation of the Peregrine soliton in optics (2010) and in water (2011). Dissipative Kerr solitons in microresonators (from 2014) are now the basis of chip-scale optical frequency combs. Generalized hydrodynamics (2016) gives a theory of soliton gases and of integrable systems out of equilibrium. Experiments on random integrable waves in fibres and water tanks test the statistics of integrable turbulence. Open problems: predicting rogue waves in the real ocean from measured spectra, the stability of soliton gases when integrability is broken, and the theory of dispersive shocks in two dimensions.

**Sources.** Whitham, *Linear and Nonlinear Waves* (1974); Ablowitz, *Nonlinear Dispersive Waves: Asymptotic Analysis and Solitons* (2011); Drazin and Johnson, *Solitons: An Introduction* (1989); Dauxois and Peyrard, *Physics of Solitons* (2006).

**Lean.** Mathlib can check that a given function solves a PDE: the KdV soliton sech² profile and the Peregrine solution are explicit, so a Lean box can verify them by differentiation. The Lax pair identity for KdV (the compatibility of the two operators) is an algebraic check within reach. The inverse scattering transform and Whitham theory are beyond present support. Physlib has the linear wave equation but no nonlinear wave equations yet.

**Links.** Math 3.0: math3:N18 (nonlinear dispersive and wave equations), math3:N38 (Painlevé equations and Riemann-Hilbert problems), math3:N9 (PDEs), math3:N23 (asymptotics). Opens: M12; recalled by E7, Q8 and E8.

### M13 Hydrodynamic Stability and Advanced Fluid Dynamics

```yaml
code: M13
title: Hydrodynamic Stability and Advanced Fluid Dynamics
slug: hydrodynamic-stability-and-advanced-fluid-dynamics
shelf: M
level: graduate
prereqs: [M5]
math3: [math3:N9]
pages: 420
physh: ["Fluid Dynamics", "Nonlinear Dynamics"]
status: planned
state: 2026-12
```

**Why read it.** M5 shows that smooth flows become unstable, but stops at the first sign of instability. This volume asks when and how a flow loses its stability, and what it becomes: the linear theory of shear flows, the transition to turbulence, rotating and stratified flows in the ocean and the atmosphere, flows faster than sound, and flows in channels thinner than a hair. It is the bridge from M5 to the research of M11 and M12.

**Milestone.** The critical Reynolds number of plane Poiseuille flow, about 5772, computed from the Orr-Sommerfeld equation with your own Go solver (as Orszag did in 1971), and compared with the much lower Reynolds numbers at which real channel and pipe flows become turbulent, with the explanation by transient growth.

**Chapters.** 1 Stability: what does it mean for a flow to be stable? Linear and nonlinear stability, normal modes and energy methods. 2 Convection: when does a heated layer start to move? Rayleigh-Bénard convection and the critical Rayleigh number of 1708 for rigid walls. 3 Centrifugal instability: why do Taylor vortices form between rotating cylinders? Rayleigh's criterion and Taylor's experiment of 1923. 4 Shear instabilities: why do clouds show waves? Kelvin-Helmholtz instability, Rayleigh's inflection point theorem and the Richardson number. 5 Parallel shear flows: why does a pipe become turbulent below the linear threshold? The Orr-Sommerfeld equation, Squire's theorem, non-normal operators and transient growth. 6 Transition to turbulence: how does turbulence start? Puffs, slugs and the directed percolation picture of the onset of turbulence. 7 Rotating flows: why do hurricanes turn? The Coriolis force, the Taylor-Proudman theorem, geostrophic balance and Ekman layers. 8 Stratified flows: why does the ocean have internal waves? Buoyancy frequency, internal gravity waves and the Boussinesq approximation. 9 Geophysical waves: what sets the weather patterns? Rossby waves, the quasi-geostrophic equations and baroclinic instability. 10 Compressible flow: what happens near the speed of sound? Sound, the Mach number, shocks, the Rankine-Hugoniot conditions and nozzles. 11 Microfluidics: how do fluids move at small scales? Low Reynolds number flow, electrokinetics, droplets and mixing. 12 Instabilities of interfaces: why does a jet of water break into drops? Rayleigh-Plateau, Rayleigh-Taylor and Saffman-Taylor instabilities.

**Experiments.** Home labs: (1) Rayleigh-Bénard cells in a thin layer of oil with fine powder, heated from below on a pan, with the cell size measured from a photo; (2) Taylor vortices in a clear bottle between a rotating inner cylinder (a hand drill at low speed) and the bottle, made visible with rheoscopic fluid or soap; (3) the Rayleigh-Plateau break-up of a thin stream from a tap, filmed in slow motion, with the drop spacing compared with the fastest-growing wavelength; (4) a Kelvin-Helmholtz tank of salt water and fresh water tilted by hand; (5) a rotating tank on a record player that shows Taylor columns and geostrophic flow. Real data: the original measurements of Reynolds (1883) on the transition in a pipe; Argo float profiles of the ocean for the buoyancy frequency; ERA5 reanalysis fields for Rossby waves in the jet stream.

**Simulations.** `orrsommerfeld`: a Chebyshev spectral solver for the Orr-Sommerfeld equation; the check is the critical Reynolds number 5772.22 and the critical wavenumber 1.02. `benard`: the linear stability of a layer heated from below; the checks are the critical Rayleigh numbers 1708 (rigid walls) and 657.5 (free surfaces). `shallowwater`: the rotating shallow-water equations on a periodic domain; the checks are the conservation of mass and energy and the dispersion relation of Poincaré waves. `riemann`: the Sod shock tube with a Godunov scheme; the check is the exact solution.

**Recent research.** The onset of turbulence in pipe and channel flows behaves as a phase transition of the directed percolation class (Avila and colleagues, Science 2011; Lemoult and colleagues, Nature Physics 2016). Convection at very high Rayleigh numbers and the "ultimate regime" are still debated between experiments (He and colleagues, Physical Review Letters 2012) and simulations. Machine learning is now used to model and control unstable flows. Open problems: a full theory of subcritical transition, and the heat transport of convection at the Rayleigh numbers of stars and planets.

**Sources.** Drazin and Reid, *Hydrodynamic Stability* (2nd edition, 2004); Schmid and Henningson, *Stability and Transition in Shear Flows* (2001); Vallis, *Atmospheric and Oceanic Fluid Dynamics* (2nd edition, 2017); Landau and Lifshitz, *Fluid Mechanics* (2nd edition, 1987).

**Lean.** Mathlib has the linear algebra of the eigenvalue problems in finite dimensions, and the Chebyshev discretization is a matrix problem that Lean can state. Physlib has a fluid dynamics folder with the Euler equations and Cauchy flow (`Physlib/FluidDynamics`), which chapter 1 can cite. Squire's theorem is a short algebraic transformation and a Lean box target. The stability of the full Navier-Stokes equations has little support, with a written reason.

**Links.** Math 3.0: math3:N9 (the partial differential equations of fluids). Recalls M5. Opens M11 and supports M12, B6 and B11.

## Research

### M11 Turbulence

```yaml
code: M11
title: Turbulence
slug: turbulence
shelf: M
level: research
prereqs: [M13, T4]
math3: [math3:N30]
pages: 420
physh: ["Fluid Dynamics", "Statistical Physics & Thermodynamics", "Nonlinear Dynamics"]
status: planned
state: 2026-12
```

**Why read it.** Turbulence is in every river, every jet engine and every star, and it is the classic unsolved problem of classical physics. Its equations are known, yet no theory predicts its statistics from first principles. This volume brings you to the frontier: the statistical theory from Kolmogorov to intermittency, the transition to turbulence as a phase transition, the mathematics of singularities, and the large simulations and open data sets on which the field now rests.

**Milestone.** Kolmogorov's four-fifths law, derived exactly from the Navier-Stokes equations for homogeneous isotropic turbulence, and tested on open data from direct numerical simulations (the Johns Hopkins Turbulence Databases), together with the measured departure of higher-order structure functions from Kolmogorov's 1941 scaling.

**Chapters.** 1 The problem of turbulence: why does a theory of turbulence not exist? Reynolds decomposition, the closure problem and the evidence for universality. 2 Statistical description: what can be predicted? Ensembles, homogeneity, isotropy, correlation functions and spectra. 3 Kolmogorov 1941: why does the energy spectrum fall as k^(-5/3)? The energy cascade, the dissipation range and the exact four-fifths law. 4 Intermittency: why do the data deviate from Kolmogorov? Structure functions, anomalous scaling, multifractal models and the refined similarity hypothesis. 5 Field theory and the renormalization group: can methods of T4 compute the exponents? Functional methods, the RG for randomly stirred fluids, and their successes and limits. 6 Lagrangian turbulence: how does a particle move in turbulence? Particle tracking, Richardson dispersion and the statistics of acceleration. 7 Two-dimensional turbulence: why does energy go to large scales in a soap film? The inverse cascade and the enstrophy cascade (Kraichnan). 8 Wall turbulence: what sets the drag in a pipe? The logarithmic law, coherent structures and very-large-scale motions. 9 The transition to turbulence: how does laminar flow become turbulent? Puffs and slugs in pipe flow, and the transition as directed percolation. 10 Rotating, stratified and convective turbulence: how do the ocean and the atmosphere differ from a pipe? Rotation, stratification and turbulent convection. 11 Turbulence in plasmas and superfluids: what is the same and what is different? MHD turbulence in the solar wind, and quantized vortices in superfluid helium. 12 Singularities and anomalous dissipation: can the equations blow up? Onsager's conjecture, convex integration and the search for blow-up in the Euler equations. 13 Modelling and data: how do engineers compute turbulent flows? RANS and large-eddy simulation, wall models, and closures learned from data.

**Experiments.** Experiments of the field, with open data: the Johns Hopkins Turbulence Databases (isotropic turbulence, channel flow, MHD and rotating stratified flows), accessed by the reader's own Go client through the public web service; tidal-channel spectra of Grant, Stewart and Moilliet (1962), the first strong test of the k^(-5/3) law; the Princeton Superpipe measurements of pipe friction at very high Reynolds number (Zagarola and Smits 1998, McKeon and colleagues 2004); the Göttingen Variable Density Turbulence Tunnel (Bodenschatz and colleagues, Review of Scientific Instruments 2014); the pipe-flow transition experiments of Avila and colleagues (Science 2011) and the Couette-flow experiments of Lemoult and colleagues (Nature Physics 2016); solar-wind turbulence spectra from Parker Solar Probe and Wind data (NASA CDAWeb); superfluid helium turbulence visualized by particle tracking.

**Simulations.** `spectral3d`: a pseudospectral solver for forced isotropic turbulence at modest resolution in Go; the energy balance closes and the four-fifths law holds in the inertial range at the reached Reynolds number. `jhtdb`: a client that fetches velocity data and computes structure functions up to order 8; the exponents agree with the published She-Leveque values within their errors. `puff`: a reduced model of pipe-flow puffs and a coupled-map model of directed percolation; the critical exponents agree with the directed percolation class. `turb2d`: two-dimensional turbulence; the inverse energy cascade and the k^(-3) enstrophy range appear. `lagrange`: particle tracking in the database flow; Richardson's t³ law in a limited range. `les`: a large-eddy simulation of channel flow with a Smagorinsky model, compared with database statistics.

**Recent research.** The onset of sustained turbulence in pipe flow is set by the balance of puff decay and puff splitting, at a Reynolds number near 2040 (Avila and colleagues, Science 2011), and the transition in Couette flow is a directed percolation phase transition (Lemoult and colleagues, Nature Physics 2016; in pipe flow, Lemoult and colleagues, Nature Physics 2024). Isett (Annals of Mathematics 2018) proved the Hölder-1/3 side of Onsager's conjecture: there are weak solutions of the Euler equations that dissipate energy. Chen and Hou gave a computer-assisted proof of finite-time blow-up for the three-dimensional Euler equations with smooth data in a domain with a boundary (Proceedings of the National Academy of Sciences 2025). A preprint from a team at Google DeepMind with Wang, Lai, Gómez-Serrano and Buckmaster (arXiv 2025) found families of unstable self-similar blow-up solutions with physics-informed neural networks; these are numerical results, not proofs. Open problems: a derivation of intermittency exponents from the Navier-Stokes equations, the regularity of three-dimensional Navier-Stokes without boundary (a Millennium Prize problem), the behaviour of wall turbulence at the highest Reynolds numbers, and trustworthy closures learned from data.

**Sources.** Frisch, *Turbulence: The Legacy of A. N. Kolmogorov* (1995); Pope, *Turbulent Flows* (2000); Davidson, *Turbulence: An Introduction for Scientists and Engineers* (2nd edition, 2015); Tennekes and Lumley, *A First Course in Turbulence* (1972).

**Lean.** Physlib states the Navier-Stokes and Euler equations. A Lean box can derive the energy balance for smooth solutions on a torus, and the algebraic steps of the Kármán-Howarth equation that leads to the four-fifths law. The existence of singularities, Onsager's conjecture and intermittency have no Lean support; Isett's proof and the computer-assisted proof of Chen and Hou are far from formalization.

**Links.** Math 3.0: math3:N30 (mathematical fluid dynamics), math3:N22 (evolution equations), math3:P4 (stochastic processes), math3:C10 (numerical PDE). Recalled by A15, B6, B11, E10 and E11.

### M12 Pattern Formation and Self-Organization

```yaml
code: M12
title: Pattern Formation and Self-Organization
slug: pattern-formation-and-self-organization
shelf: M
level: research
prereqs: [M10, T5]
math3: []
pages: 380
physh: ["Nonlinear Dynamics", "Physics of Living Systems", "Polymers & Soft Matter"]
status: planned
state: 2026-12
```

**Why read it.** The stripes of a zebra, the hexagons of a heated pan, the spirals of a chemical reaction and the dunes of a desert form without a plan. Systems driven away from equilibrium make patterns, and the same few equations describe them. This volume gives you the theory of pattern formation from linear instability to amplitude equations and defects, and takes you to current research on living and active matter, where the patterns are made by cells and motors.

**Milestone.** The amplitude (Ginzburg-Landau) equation derived near the onset of a stationary instability, and its predictions for the band of stable patterns (the Eckhaus boundary) and for the selection of stripes and hexagons, compared with Rayleigh-Bénard convection and with Turing patterns in the CIMA reaction.

**Chapters.** 1 Patterns out of equilibrium: why does a uniform state break up? Driven systems, the classification of instabilities and the role of symmetry. 2 Linear instability: which wavelength grows first? Dispersion relations and the types I, II and III of Cross and Hohenberg. 3 Turing patterns: how can diffusion destabilize a chemical system? The Turing mechanism and its experimental confirmation. 4 Convection: why do hexagons form in a heated pan? Rayleigh-Bénard and Bénard-Marangoni convection from onset to spiral defect chaos. 5 Amplitude equations: what is universal near onset? The real Ginzburg-Landau equation, the Swift-Hohenberg model and the Eckhaus and zigzag instabilities. 6 Pattern selection: stripes, squares or hexagons? Resonant triads, symmetry arguments and Faraday waves. 7 Defects and phase dynamics: how do patterns age? Dislocations, grain boundaries and the phase diffusion equation. 8 Oscillatory media: what makes spirals and chemical waves? The complex Ginzburg-Landau equation, the Belousov-Zhabotinsky reaction, spiral waves and spatiotemporal chaos. 9 Excitable media: why can a heart fibrillate? Fronts, pulses and spiral breakup in cardiac tissue. 10 Fronts and interfaces: how does a snowflake choose its shape? Front propagation, the Mullins-Sekerka instability, dendrites and phase-field models. 11 Synchronization in space: can oscillators form patterns of order and disorder? Coupled oscillator arrays and chimera states. 12 Patterns in living matter: how does an embryo get its stripes? Morphogen gradients, mechanochemical patterns, Min protein waves and active nematics. 13 Non-reciprocal and active patterns: what if the action is not equal to the reaction? Non-reciprocal phase transitions, odd dynamics and patterns in active matter. 14 Patterns in the landscape: why do sand ripples, dunes and vegetation stripes form? Geomorphic and ecological patterns, with satellite data.

**Experiments.** Experiments of the field: the first experimental Turing patterns in the CIMA reaction (Castets, Dulos, Boissonade and De Kepper, Physical Review Letters 1990; Ouyang and Swinney, Nature 1991); Rayleigh-Bénard convection in gases at high precision and spiral defect chaos (review by Bodenschatz, Pesch and Ahlers, Annual Review of Fluid Mechanics 2000); Faraday waves in shaken fluid layers; the Belousov-Zhabotinsky reaction; Min protein waves reconstituted on membranes (Loose and colleagues, Science 2008); the stripes of the zebrafish and the angelfish (Kondo and Asai, Nature 1995); odd dynamics of living chiral crystals of starfish embryos (Tan and colleagues, Nature 2022). Open data: Sentinel-2 satellite images from the Copernicus programme, used to measure the wavelength of vegetation bands and dune fields; Libbrecht's published snow crystal growth data. A self-learner can run the Belousov-Zhabotinsky reaction in a Petri dish (with a chemical safety box), see Bénard-Marangoni cells in oil with aluminium powder in a heated pan, and make Faraday waves on a speaker driven by a phone.

**Simulations.** `turing`: a two-species reaction-diffusion model (Gray-Scott and Brusselator); the critical wavenumber agrees with the linear theory. `swifthohenberg`: the Swift-Hohenberg equation by a pseudospectral method; the stability band agrees with the Eckhaus boundary of the amplitude equation. `cgl`: the complex Ginzburg-Landau equation; the Benjamin-Feir-Newell criterion separates stable plane waves from phase turbulence. `spiral`: an excitable medium (Barkley model); spirals form and break up as in cardiac models. `phasefield`: a phase-field model of dendritic growth; the tip speed scales with undercooling as predicted by microscopic solvability. `kuramoto2d`: nonlocally coupled oscillators; the chimera state of Abrams and Strogatz appears. `vegetation`: the Klausmeier model; the band wavelength is compared with satellite measurements.

**Recent research.** Non-reciprocal interactions, in which the action is not equal to the reaction, give new kinds of phase transitions controlled by exceptional points (Fruchart, Hanai, Littlewood and Vitelli, Nature 2021); non-reciprocal versions of the Cahn-Hilliard equation now give travelling and oscillating patterns. Living chiral crystals of starfish embryos show odd elastic dynamics (Tan and colleagues, Nature 2022). Reconstituted protein systems such as Min waves are now quantitative tests of mechanochemical pattern theory. Active nematics show turbulence-like flows with topological defects, linking this volume to T10. Open problems: a general theory of pattern selection far from onset, the role of noise and mechanics in biological patterning, and the prediction of ecological patterns under climate change.

**Sources.** Cross and Hohenberg, "Pattern formation outside of equilibrium" (Reviews of Modern Physics 1993); Cross and Greenside, *Pattern Formation and Dynamics in Nonequilibrium Systems* (2009); Hoyle, *Pattern Formation: An Introduction to Methods* (2006); Murray, *Mathematical Biology*, volume 2 (3rd edition, 2003).

**Lean.** Mathlib can verify the linear stability analysis: the dispersion relation of a reaction-diffusion system is the eigenvalue problem of a 2 by 2 matrix, and the Turing condition is a set of inequalities that Lean can check. The derivation of amplitude equations is a formal multiple-scale expansion, which has no library support. Pattern selection and defect dynamics have little support.

**Links.** Math 3.0: math3:N9 (PDEs), math3:N10 (dynamical systems and bifurcations), math3:C23 (mathematical biology), math3:N23 (asymptotics for multiple scales). Recalled by T10 and B8.

## Coverage

The `physh` fields of shelf M cover ten APS PhySH disciplines. The table gives the volumes at each level; coverage.md has the full table across all shelves.

| PhySH discipline | Undergraduate | Graduate | Research |
| --- | --- | --- | --- |
| General Physics | M1, M2, M3 | M8 | |
| Nonlinear Dynamics | M4 | M8, M9, M10 | M11, M12 |
| Fluid Dynamics | M5, M6 | M10 | M11 |
| Interdisciplinary Physics | M6 | | |
| Condensed Matter, Materials & Applied Physics | | M7 | |
| Polymers & Soft Matter | | M7 | M12 |
| Gravitation, Cosmology & Astrophysics | | M9 | |
| Atomic, Molecular & Optical | | M10 | |
| Statistical Physics & Thermodynamics | | | M11 |
| Physics of Living Systems | | | M12 |

Nonlinear Dynamics and Fluid Dynamics have their main homes here, with graduate and research volumes on this shelf: M8, M9 and M10 at graduate level, and M11 and M12 at research level. Fluid Dynamics has only one graduate volume on the shelf (M10, through water waves), and that is the reason for proposed change 1. The other disciplines in the table have their main homes on other shelves. Shelf M adds to them through elasticity and soft solids (M7), celestial mechanics (M9), optical solitons (M10), the statistics of turbulence (M11) and patterns in living matter (M12).

## Concept homes

Each concept below has its home on shelf M: the volume that defines and explains it in full. Other volumes recall it in a paragraph and link here. Concepts used here but homed elsewhere are linked, not re-homed: dimensional analysis and similarity (F1), uncertainty and fitting (F2, F6), numerical integrators (F5), the calculus of variations as a method (F4), Fourier series and transforms as methods (F3, F4), Green's functions and asymptotic methods (F10), Berry's phase (Q3), phase transitions and the renormalization group (T4), active matter (T10), seismology (B10).

| Concept | Home |
| --- | --- |
| Kinematics in one, two and three dimensions; projectile motion | M1 |
| Newton's three laws; inertial mass | M1 |
| Friction (static and kinetic), contact forces, drag at low and high speed (as forces) | M1 |
| Momentum, impulse, centre of mass, rocket equation | M1 |
| Work, kinetic and potential energy, work-energy theorem, conservative forces | M1 |
| Collisions, coefficient of restitution | M1 |
| Torque, moment of inertia, rolling, fixed-axis rotation, statics | M1 |
| Angular momentum and its conservation | M1 |
| Newton's law of gravitation, shell theorem, Cavendish experiment, Newton's Moon test | M1 |
| Kepler's laws and the Kepler problem (Newtonian solution) | M1 |
| Non-inertial frames, centrifugal and Coriolis forces, Foucault pendulum | M1 |
| Simple harmonic oscillator, damping, quality factor Q | M2 |
| Driven oscillator and resonance | M2 |
| Coupled oscillators, normal modes, beats | M2 |
| Wave equation, d'Alembert solution, wave speed on a string | M2 |
| Impedance, reflection and transmission of mechanical waves | M2 |
| Standing waves and harmonics | M2 |
| Phase and group velocity, dispersion relation | M2 |
| Doppler effect for sound | M2 |
| Interference and diffraction of mechanical waves (optical interference is homed in E3) | M2 |
| Generalized coordinates, Lagrangian, Euler-Lagrange equations | M3 |
| Hamilton's principle of stationary action | M3 |
| Noether's theorem (classical mechanics) | M3 |
| Classical scattering, Rutherford cross section (classical derivation) | M3 |
| Small oscillations about equilibrium in many dimensions | M3 |
| Inertia tensor, Euler's equations, intermediate-axis theorem, symmetric top | M3 |
| Hamilton's equations, Legendre transform, phase space | M3 |
| Poisson brackets, canonical transformations | M3 |
| Liouville's theorem | M3 |
| Hamilton-Jacobi equation, action-angle variables | M3 |
| Adiabatic invariants (classical) | M3 |
| Runge-Lenz vector | M3 |
| Fixed points, bifurcations (saddle-node, pitchfork, transcritical, Hopf) | M4 |
| Limit cycles, van der Pol oscillator | M4 |
| Synchronization, Adler equation, Kuramoto model | M4 |
| Poincaré sections | M4 |
| Logistic map, period doubling, Feigenbaum universality | M4 |
| Lorenz system and strange attractors | M4 |
| Lyapunov exponents, fractal dimension of attractors | M4 |
| Delay embedding and nonlinear time series analysis | M4 |
| Hydrostatics, buoyancy | M5 |
| Continuity equation for fluids, Euler equations, Bernoulli's theorem | M5 |
| Vorticity, circulation, Kelvin's circulation theorem | M5 |
| Potential flow, Kutta-Joukowski lift, d'Alembert's paradox | M5 |
| Navier-Stokes equations, Newtonian viscosity, Poiseuille and Couette flows | M5 |
| Reynolds number in flows (the general method of similarity is homed in F1) | M5 |
| Stokes flow, Stokes drag, scallop theorem | M5 |
| Boundary layers, Blasius solution, separation | M5 |
| Kelvin-Helmholtz and Rayleigh-Taylor instabilities | M5 |
| Onset of Rayleigh-Bénard convection (linear theory) | M5 |
| Surface water waves and their dispersion relation | M5 |
| Reynolds's pipe experiment, friction factor, Moody diagram | M5 |
| Shock waves in gases, Mach cone, de Laval nozzle | M5 |
| Acoustic wave equation, acoustic impedance, decibel | M6 |
| Radiation from monopoles, dipoles and pistons | M6 |
| Pipes, horns, Webster horn equation | M6 |
| Helmholtz resonator | M6 |
| Chladni figures, vibrations of bars and plates | M6 |
| Musical acoustics, formants | M6 |
| Room acoustics, Sabine reverberation formula | M6 |
| SOFAR channel, outdoor sound propagation | M6 |
| Ultrasound physics (pulse-echo, attenuation); medical imaging is homed in B5 | M6 |
| Sonic boom and nonlinear acoustics | M6 |
| Stress and strain tensors, Cauchy stress, large deformations | M7 |
| Linear elasticity, Lamé constants, anisotropic elasticity | M7 |
| Elastic waves in solids (P, S, Rayleigh, Love) | M7 |
| Beams, plates, torsion | M7 |
| Euler buckling and elastic stability | M7 |
| Wrinkling and mechanics of thin sheets | M7 |
| Hertz contact | M7 |
| Griffith fracture criterion, stress intensity | M7 |
| Plasticity (continuum level), yield criteria | M7 |
| Viscoelasticity, rheology, non-Newtonian fluids | M7 |
| Rubber elasticity models (neo-Hookean, Mooney-Rivlin) at the continuum level | M7 |
| Mechanical metamaterials, auxetics, topological mechanics, odd elasticity | M7 |
| Liouville-Arnold integrability | M8 |
| Lax pairs, Toda lattice, Calogero-Moser system | M8 |
| Canonical perturbation theory, small divisors, Birkhoff normal form | M8 |
| KAM theorem | M8 |
| Standard map, Poincaré-Birkhoff theorem, Aubry-Mather sets, Greene's criterion | M8 |
| Chirikov resonance overlap, Arnold diffusion, Nekhoroshev stability | M8 |
| Hannay angle | M8 |
| Billiards (classical) | M8 |
| Symplectic integrators and backward error analysis (theory; the Verlet method is homed in F5) | M8 |
| Hénon-Heiles model | M8 |
| Orbital elements, Kepler's equation | M9 |
| Orbit determination (Laplace, Gauss, least-squares refinement) | M9 |
| Hohmann transfer, Lambert's problem, gravity assist | M9 |
| Restricted three-body problem, Jacobi integral, Lagrange points, halo orbits | M9 |
| Secular perturbation theory (Laplace-Lagrange) | M9 |
| Mean-motion resonances, Kirkwood gaps | M9 |
| Kozai-Lidov effect | M9 |
| Tides, tidal friction, tidal locking | M9 |
| Yarkovsky and YORP effects | M9 |
| Stability of the solar system | M9 |
| Transit timing variations (dynamics) | M9 |
| Planetary defence, kinetic impact deflection, the DART experiment | M9 |
| Burgers equation, shock formation by characteristics | M10 |
| KdV, NLS and sine-Gordon equations | M10 |
| Solitons, Zabusky-Kruskal experiment | M10 |
| Fermi-Pasta-Ulam-Tsingou problem | M10 |
| Inverse scattering transform | M10 |
| Whitham modulation theory | M10 |
| Dispersive shock waves, undular bores | M10 |
| Modulational (Benjamin-Feir) instability, Peregrine soliton, rogue waves | M10 |
| Optical fibre solitons and dissipative Kerr solitons (as nonlinear waves; lasers are homed in E6) | M10 |
| Tsunamis (shallow-water propagation) | M10 |
| Soliton gases, integrable turbulence | M10 |
| Kolmogorov 1941 theory, energy cascade, four-fifths law | M11 |
| Intermittency, anomalous scaling, multifractal model | M11 |
| Richardson dispersion, Lagrangian turbulence | M11 |
| Two-dimensional turbulence, inverse cascade | M11 |
| Wall turbulence, logarithmic law of the wall | M11 |
| Transition to turbulence, puffs, directed percolation in shear flows | M11 |
| Onsager's conjecture and anomalous dissipation | M11 |
| Large-eddy simulation and turbulence closures | M11 |
| Turing instability | M12 |
| Swift-Hohenberg model, amplitude (Ginzburg-Landau) equations of patterns | M12 |
| Eckhaus and zigzag instabilities | M12 |
| Faraday waves | M12 |
| Spiral waves, excitable media, Belousov-Zhabotinsky reaction | M12 |
| Mullins-Sekerka instability, dendritic growth, phase-field models | M12 |
| Chimera states | M12 |
| Non-reciprocal pattern formation | M12 |
| Vegetation and dune patterns | M12 |

## Proposed changes

Applied to the catalogue on 2026-12-17: item 1 (M13 is now in the catalogue and planned above, and M11 needs M13 and T4), which replaces item 2; item 3; and item 4 for M3, M5 and M11. The links of M9 to math3:C43 and of M10 to math3:N18 were not applied, because those Math 3.0 volumes are research volumes and a graduate volume cannot need a higher level; M9 and M10 name them as further reading.

1. **A graduate volume on fluid dynamics.** Shelf M has no graduate home for hydrodynamic stability, rotating and stratified flows, compressible gas dynamics and microfluidics. M5 gives only the linear onset of instabilities, and M11 starts at research level. Proposal: a new graduate volume M13 Hydrodynamic Stability and Advanced Fluid Dynamics, prerequisites [M5], math3 [math3:N9], about 420 pages, PhySH "Fluid Dynamics". Then M11 Turbulence would take [M13, T4] in place of [M7, T4], because turbulence needs stability theory more than it needs elasticity. If the new volume is not accepted, the second change below still holds.
2. **M11 prerequisites.** M7 Continuum Mechanics and Elasticity is a weak prerequisite for M11 Turbulence: only its chapter on rheology is used. If no M13 is added, the proposal is M11 [M5, T4]. M5 is undergraduate (year 3) and T4 is graduate, so the level rule holds.
3. **F1 as a prerequisite of M5.** M5 uses dimensional analysis and similarity in every chapter, and F1 is their home. F1 is not in the closure of M3. Proposal: M5 [M3, F1]. F1 is year 1 and M5 is year 3, so the year rule holds.
4. **Math 3.0 prerequisites.** M3 uses the calculus of variations and the spectral theorem in every part; proposal: M3 math3 [math3:N4, math3:A2], or at least [math3:N4]. M5 uses vector calculus and complex potentials; proposal: M5 math3 [math3:N2, math3:N5]. M9 uses math3:C43 Celestial Mechanics; proposal: M9 math3 [math3:C43]. M10 uses math3:N18; proposal: M10 math3 [math3:N18]. M11 uses math3:N30; proposal: M11 math3 [math3:N30]. These do not change the physics graph.
