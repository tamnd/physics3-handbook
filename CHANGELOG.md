# Changelog

All notable changes to the handbook are recorded in this file. The versions follow the releases of the handbook: a patch release `v0.x.y` after some pull requests, a minor release `v0.x.0` at the end of a milestone. A change to a released label, a concept home, a quantity symbol or a volume code is marked "Breaking:".

## Unreleased

### Added

- F3 chapter 5, "Fields and the gradient", part 1 (en, vi): six sections on scalar fields and their maps, vector fields and field lines, the gradient, the directional derivative, the force from a potential and gradients from a real map, with 12 worked examples, 7 checks, 15 exercises with their solutions, a summary and notes. It has 26 figures, four of them planned as moving figures (contour-surface, gradient-probe, directional-slope and ball-on-hill), the data set `data/F3/elevation-hill` (SRTM heights of Núi Bà Đen, with its licence and citation), the homes of scalar-field, field-map and force-from-potential at their sections, the quantities and the symbols of the chapter in `quantities.yaml` and `notation/registry.yaml`, the references schey2005, riley2006, humboldt1817, farr2007, nasajpl2013 and tilezen2026, the Vietnamese translation of the chapter and its figure labels, and 18 terms in the Vietnamese glossary.
- M2 back matter (en, vi): the milestone check `04-m2-milestone-check.md` (the five modes of the chain of `lab:chn-beaded-string`, the limit to the wave equation and the dispersion relation against the simulated readings, with three questions and their answers) and where to go next `05-m2-where-next.md` (M3, M5, M6, E3, Q1 and E1).
- M2 index marks for Chapters 3, 5, 7 and 9 (en, vi): 170 marks in each language, in the section files, so that each chapter of M2 now has its marks.
- F3 chapter 4, "Multiple integrals", part 2 (en, vi): the lab `lab:mul-cardboard` (where a notched card balances, hung from three holes, against the double integral, with simulated readings), six misconceptions, two exercises on the lab with their solutions, a line of the summary, and 4 figures.
- F3 chapter 4, "Multiple integrals", part 1 (en, vi): the opening and six sections on double integrals, polar coordinates, triple integrals, cylindrical and spherical coordinates, the Jacobian and the inside of the Earth, with 12 worked examples and 7 checks, then 19 exercises with their solutions, the summary and the notes. It has 33 figures, 4 of them moving, the data set `data/F3/prem` with the density of PREM typed from Table 1 of the paper and its script, the Go example `examples/F3/discbeta` (the factor 1/2 of a disc by a grid, by random points and by rings), the F3 quantities of the chapter in `quantities.yaml`, its entries in `notation/registry.yaml`, the homes of area-element, volume-element and density-profile at their sections, the references chen2015, jacobi1841, cavalieri1635 and hirose2013, notes in nima2000, newton1687 and petit2010, and 16 glossary terms. The lab and the misconceptions come in part 2.
- F3 chapter 2, "Derivatives and series" (en, vi): eight sections on rates and finite differences, Taylor series, the small parameter, the error of a truncated series, the period of a pendulum at large amplitude and the harmonic approximation near a minimum, with 9 worked examples, 7 checks, the lab `lab:ser-big-swing` on the period of a large swing, 6 misconceptions, 21 exercises with their solutions and a summary. It has 34 figures, `examples/F3/pendperiod` for the period of a pendulum by the arithmetic-geometric mean, with its tests, the F3 quantities of the chapter in `quantities.yaml`, its entries in `notation/registry.yaml`, the homes of small-parameter, leading-order and harmonic-approximation at their sections, the references nima2000, taylor1715, dyson1952, fan2023 and cox1984, the Vietnamese translation of the chapter and its figure labels, and 15 terms of the chapter in the Vietnamese glossary.

### Fixed

- The Vietnamese text of E1 chapters 4, 5, 7, 10 and 12 has the 18 index marks that it lacked, so each file has as many marks as the English: Marshall, Stolzenburg, Peek's law, William Thomson, the absolute electrometer, the Van Allen belts, n-type, p-type, the Faraday disc, Westinghouse, Tesla, the mechanical model of the vacuum, Hertz, Dirac, special relativity, the galvanometer, Rosa and Dorsey. The text does not change.
- E1 chapter 13 has its index marks, in English and Vietnamese: 35 in the seven sections (the equations of Maxwell in empty space, Fizeau and his toothed wheel, the Laplacian, the method of Yee, the wave number, linear, circular and elliptical polarization, unpolarized light, the polarizer and the wire grid, Hertz, Edwin Land, the liquid crystal display, Malus and his law, sunlight, Poynting, the laser pointer, Kepler, the solar sail, the comet, the Lorentz force of a wave, the mirror, ozone, the ionosphere, the microwave oven with its standing wave, turntable and magnetron, the ether, Michelson and Morley). The text does not change.

### Changed

- M2 ch10 `05-dsp-swell-wake.md`: an N001 allow for the two group velocities of the swell example, whose period in brackets is the argument of $v_\mathrm{g}$. It replaces the N002 allow that #528 removed.
- `EDITION` pins physics3-agent v0.1.4 (#528). Its new checks: S012 (a character in math that KaTeX does not take) and S013 (a command in math that a build does not know) are faults, and N004 (a new value of a symbol in an example) is a warning. phb writes `\unit` for the PDF, the EPUB and the site. From v0.1.3: a unit takes the prefix macros of siunitx, as `\qty{20}{\micro T}`, and a `\qty` or a `\const` that phb cannot write (U005, U007) is a fault. `docs/content-format.md` section 6 tells the prefix macros and the two faults. The 63 `phb:allow` comments that allow nothing with v0.1.4 (S004) are gone: 53 in `content/` and 10 in `i18n/vi/`, and the vi files of the changed English files have the new `source_hash`. `scripts/prebuild.sh` stores the checks of the release (`phb release --stage check`), so that `phb release` does not check again.
- `lean/book.json` from physics3-lean v0.0.10, with 87 ties: 53 of M1, 20 of M2 and 14 of E1. The derivations that the text already gave in E1 chapter 10 and M2 chapter 3 are now `der:` blocks (en, vi) with no new text: `der:far-rod-power`, `der:far-generator` and `der:far-transformer`, and `der:rsn-mean-power` and `der:rsn-half-power`. Lean ties all five. `EDITION` pins physics3-lean v0.0.10 (commit 0cb2d9e). The Lean box of `der:far-coast` now also covers `der:far-rod-power` and `der:far-generator`, and new boxes (en, vi) cover `der:far-transformer` and `der:rsn-mean-power` with `der:rsn-half-power`.
- The budget of F3 chapter 1 is 42 pages, the pages that the build of v0.1.6 counted (B001), by the rule of #390; the figures stay. The F3 volume goes from 450 to 464 pages (`volume.yaml`, en and vi), and `docs/plan/volumes/F3.md` says why.
- `lean/book.json` from physics3-lean v0.0.11, with 96 ties: 53 of M1, 29 of M2 and 14 of E1. The 9 new ties are in M2 chapters 1, 6 and 7: `der:sho-hanging`, `der:sho-spring-mass`, `der:weq-continuum`, `der:weq-initial`, `der:trw-energy`, `der:trw-power`, `der:trw-impedance`, `der:trw-join` and `der:trw-quarter`, each with a Lean box (en, vi). `der:weq-general` has no tie yet.

## [0.1.6] - 2026-12-21

### Added

- `sims/A1/skychart`, the sky for a date, a time and a place: the altitude and azimuth of the Sun, the Moon, five planets and 60 bright stars by one rotation from the equator to the horizon, the sunrise, the noon and the sunset, and the equation of time and the length of the day over a year. Its tests check the altitude of the pole against the latitude to 1e-9 degree, the sidereal time against Meeus, the Sun against the NOAA solar calculator within 1 minute and the Sun, the Moon and the planets against JPL Horizons. Its model is the package `model/`, for the WebAssembly bundle of A1, and its output is for A1 chapter 1. The data sets `data/A1/noaa-solar`, `data/A1/bright-stars` and `data/A1/horizons-sky`, with their sources, licences and checksums.
- The first WebAssembly bundle of the simulations, `sims/web/M1`, with `M1/orbit`: the model of orbit is now the package `sims/M1/orbit/model`, the bundle gives `phbSim.orbit.period`, `track` and `drift` to the moving figures of the site, and its test builds the bundle for js/wasm, runs it in Node and checks it against the model run natively to 1e-12. The bundle has 1.98 MB, 0.59 MB with gzip. The decision is in `docs/plan/52-webassembly.md`, and Q12 of the open questions is answered.
- `sims/E1/fieldlines`, the field lines of point charges by RK4 along E/|E| and the flux through spheres and cubes by quadrature: its tests check where the lines end, that no two lines cross, the count of lines through the four curves of fig:gau-lines-count, the zero of E at 3 + 2 sqrt 2, the V = 0 circle, the dipole ratios 1.020 and 0.985 at 5 d, and the flux 1/6 and 1/24 of q through the faces of a cube. Its output is for E1 chapters 2 and 3.
- `sims/E1/maxwell1d`, a pulse of light in one dimension by the method of Yee: its tests check the speed 1/sqrt(eps mu) in vacuum and in four media, the pulse at a slab with eps = 4 eps0 (r = -1/3, t = 2/3, half the width, the energy 1/9 back and 8/9 in, the speed c/2), the energy of the method from step to step, the speed of a sine wave against the dispersion relation of the grid, and the growth of the method above c0 dt = dz against its formula. The values are those of `fig:emw-fdtd` in E1 chapter 13.
- The M2 back matter has the table of the constants that the volume uses (`99-back/02-m2-table-of-constants.md`, en and vi): $c$, $m_\mathrm{u}$ and $g$ with $g_\mathrm{n}$, each value with `\const[full]`, and a note that the speed of sound in air is a measured value at one temperature, not a constant.
- The A1 plan (`docs/plan/volumes/A1.md`): the notation, the budget of 710 pages (the roadmap's 400 times the rule of #390 for chapters not yet written), the 13 chapters in three parts with their sections, label prefixes, figures, moving figures, worked examples, home observations with their safety boxes, data sets, simulations, Lean targets and Math 3.0 links, and the results of M1 Chapters 11 and 12 that A1 uses by reference. `volume.yaml` of A1 in English and Vietnamese (`status: draft`), the homes of 151 A1 concepts at the chapter folders in `concepts/A.yaml`, and `notation/A.yaml` with the 53 symbols of the plan.
- The M2 front and back matter have 9 new figures (en, vi): in "How to use this book" the path from one oscillator to a string, the parts of a chapter, the speed of sound in air from the data set `speed-of-sound-air`, an oscillation and its phasor, and the map of the series; in "Are you ready?" the set-ups of Questions 1, 3 and 4 and the potential of Question 5; in the answers the beats of Question 10 and the modes of the matrix of Question 12. The kit map follows the written labs (17 items), the safety rules cover powered speakers, loads and the swing of Chapter 11, and the answers name the section of M1 to read again. "How to use this book" and "Are you ready?" fit the budget of 8 pages.
- `constants.yaml` has the mean radius of the Earth, `R_E_mean` = 6 371 008.7714 m: the mean radius (2a + b)/3 of the Geodetic Reference System 1980 of the IUGG (Moritz 2000), exact, which prints 4 digits. The tables of the constants of E1 and M1 give it (en, vi), and the E1 table gives the standard atmosphere.
- The F3 plan (`docs/plan/volumes/F3.md`): the notation, the budget of 450 pages in four parts, the 14 chapters with their sections, label prefixes, figures, moving figures, worked examples, labs, data sets, simulations, Lean targets and Math 3.0 links. `volume.yaml` of F3 in English and Vietnamese (`status: draft`), the homes of 36 F3 concepts at the chapter folders in `concepts/F.yaml`, and the notation of shelf F in `notation/F.yaml`.
- The A1 front matter (en, vi): "How to use this book" with the chapter graph, the kit with its prices and the kit map, the safety rules with "never look at the Sun" first, the units and constants of astronomy, the notation, what A1 takes from M1 (by the labels of M1 Chapters 11 and 12), the scale of the universe on one log axis, and four reading paths (`fig:a1-chapter-graph`, `fig:a1-kit-map`, `fig:a1-scale`, with their Vietnamese labels); the test "Are you ready?" of 15 questions on M1 and school mathematics, and its answers in `99-back/01-a1-answers.md`, each with the section to read again.
- The F3 front matter (en, vi): "How to use this book" with the chapter graph and the kit map (`fig:f3-chapter-graph`, `fig:f3-kit-map`, with their Vietnamese labels), the test "Are you ready?" of 15 questions on S15 and school mathematics, and its answers at the back. In the F3 plan, the kit table lists the kitchen scale in Chapter 11 and the multimeter and resistors in Chapter 13, as the kit map does.
- F3 chapter 1, "Vectors and complex numbers" (en, vi): eight sections on adding vectors, the dot and the cross product, vectors in three dimensions, complex numbers and oscillations as turning arrows, with 10 worked examples, 7 checks, the lab `lab:vec-phone-vectors` on the accelerometer of a phone, 6 misconceptions, 21 exercises with their solutions and a summary. It has 34 figures with their Vietnamese labels, the data set `data/F3/horizons-earth` (the orbit of the Earth in 2025 from JPL Horizons), `examples/F3/holdforce` for the force that holds a ring in balance, with its tests, the F3 quantities in `quantities.yaml`, the F3 entries in `notation/registry.yaml`, and the references crowe1967, euler1748, wessel1799 and wilson1901.
- Lean boxes for the 17 sections of M2 (chapters 1, 2, 10 and 11) and E1 (chapter 11) that have ties of physics3-lean v0.0.8 (en, vi): each box says what Lean checks and what it assumes. Two new derivations in E1 chapter 11, `der:lac-z-minimum` (the current is largest at X = 0) and `der:lac-cos2-mean` (the mean of the square of a cosine), with no tie yet. M1 now gives `lean_lib: M1`, so `phb check` reports its statements with no tie (L001) and its sections with ties and no box (L006) as warnings. The Vietnamese `volume.yaml` of M1 has the `source_hash` of the new English file.
- `lean/book.json` from physics3-lean v0.0.9, with 82 ties: 53 of M1, 18 of M2 and 11 of E1. The 11 new ties are `der:far-coast` and `der:far-solenoid-e` (E1 chapter 10), `der:lac-z-minimum` and `der:lac-cos2-mean` (E1 chapter 11), `der:mxw-matter` and `der:mxw-c-uncertainty` (E1 chapter 12), `der:rsn-complex-amplitude` (M2 chapter 3), and `der:cpl-mode-energy`, `der:cpl-eigen`, `der:cpl-orthogonal` and `der:cpl-beat-sum` (M2 chapter 4). `EDITION` pins physics3-lean v0.0.9 (commit 38a9eb3). Lean boxes (en, vi) for the 8 new sections with ties, and the boxes of `der:lac-driven` and `der:lac-power` now also say what Lean checks of `der:lac-z-minimum` and `der:lac-cos2-mean`.
- Seventeen figures in E1 chapter 12 (en, vi), from programs in `figs/E1/` with the values of the text: the surfaces and loops of the four laws, the charging of the capacitor of the example through a resistor, the roles of the four equations, the bound charge and bound current in matter, the two units of Weber and Kohlrausch and Maxwell's table of 1865, the two desk labs and the rule of the uncertainty as a right triangle, and one figure for each misconception.
- The E1 back matter has the table of the constants that the volume uses (`99-back/02-e1-table-of-constants.md`, en and vi): each value is `\const[full]`, so the digits come from `constants.yaml`.
- `lean/book.json` from physics3-lean v0.0.8, with 71 ties: 53 of M1, and the first ties of M2 (13, in chapters 1, 2, 10 and 11) and of E1 (5, in chapter 11). `EDITION` pins physics3-lean v0.0.8 (commit 3de2d43). The volumes M2 and E1 now give `lean_lib`, so `phb check` reports their statements with no tie (L001) and their sections with ties and no Lean box (L006) as warnings. The Vietnamese `volume.yaml` of M2 and E1 has the `source_hash` of the new English file (the one of E1 was behind since the budget changes).
- Nine terms of E1 chapter 7 in the Vietnamese glossary: declination, magnetic latitude, magnetic equator, north magnetic pole, hole, drift speed, brush, deflection and back electromotive force.
- Lean boxes in M1 chapter 7 for `der:elastic-1d`, `der:k-cm-mu` and `der:equal-masses-right-angle`, and in chapter 12 for `der:orbit-units` again, from physics3-lean v0.0.7 (en, vi).
- `lean/book.json` from physics3-lean v0.0.7, with 53 ties of M1: the elastic collision on a line, the kinetic energy of the centre of mass and of the relative motion, and the right angle after a collision of equal masses of chapter 7, the units of the orbit formulas of chapter 12 again, and the ties of v0.0.6. `EDITION` pins physics3-lean v0.0.7 (commit eecece7).
- `i18n/vi/quantities.yaml`, the Vietnamese name of each quantity of `quantities.yaml` (370 names of M1, M2 and E1), for the table of the quantities in the back matter. The names use the terms of the vi glossary, of the vi text and of the notation tables of the chapters.
- `sims/E1/rlc`, a driven series RLC circuit by RK4: its tests check the steady amplitude and phase against V0/|Z| and atan((omega L - 1/(omega C))/R), the half-power points, the width R/L and Q, and the free decay. Its output has the resonance curves and the phase for Q = 2, 10 and 50, the build-up at resonance and the free decay for E1 chapter 11.
- E1 chapter 8 notes give the results of `sims/E1/biot-savart`: the field of the loop and of a finite solenoid, the region of a Helmholtz pair within 1 and 0.1 percent of the centre field, and the spacing d = 1.116 R that makes the 1 percent region longest, in English and Vietnamese.
- `sims/M2/damped`, a damped oscillator by RK4 with linear drag, dry friction and quadratic drag: its tests check the motion against the exact solution in the three regimes, the log decrement, pi/delta = sqrt(Q^2 - 1/4) and the period against 2 pi/omega_d, the energy balance, the time to settle, the steps of 2a between the turning points with dry friction and the 1/t envelope of the quadratic drag. Its output is for M2 chapter 2. The M2 plan now names the programs `damped`, `driven`, `chain` and `packet` and the chapters that use them.
- `sims/M2/driven`, a driven damped oscillator by RK4: its tests check the steady amplitude, lag and mean power against the exact formulas, the peak and the half-power width omega0/Q, the lags at the half-power points, the build-up from rest, the beats before the steady state and the transmission of a driven support. Its output is for M2 chapter 3. The roadmap for M now uses the names `damped`, `driven`, `chain` and `packet`.
- `sims/M2/chain`, the normal modes of a chain of N beads by Jacobi rotations: its tests check the modes against the sine formula, two coupled masses, the two branches and the gap of a diatomic ring, the mode energies, Verlet against the sum of the modes and the decay of a drive above the cut-off. Its output is for M2 chapters 4, 5, 6 and 10.
- `sims/M2/packet`, a Gaussian wave packet in a dispersive medium by the FFT, for a line, a lattice, a stiff string and deep water: its tests check the FFT, the centre and the width of the packet against the exact moments of the group velocity, the Gaussian formula for a quadratic omega(k), and the speeds of the peak and of a crest. Its output is for M2 chapter 10.
- `sims/E1/rails`, a rod on rails in a magnetic field by RK4, with the energy check: its tests check the coast, the push and the motor against the exact solution, the energy balance at each step, the failure of the balance with the wrong sign in Faraday's law, B L q = m v and the order of RK4 and of Euler's method. Its output is for E1 chapter 10, Problem 10.17.
- `sims/M2/string`, the wave equation on a uniform string by the leapfrog scheme, with fixed and free ends: its tests check d'Alembert's solution, the energy of the scheme, the blow-up when the Courant number is larger than 1, the reflections at a free and a fixed end, and the mode energies of a pluck. Its output is for M2 chapters 6 and 8. The M2 plan now has `join` for Chapter 7 and `series` for Chapter 8.
- `sims/M2/join`, waves on strings joined at a point, with a fixed, a free and a dashpot end and a matching layer: its tests check the reflected and the transmitted pulses against the impedance formulas, their energies, the dashpot that reflects nothing at b = Z, and the reflection of a tone from a layer. Its output is for M2 chapter 7.
- `sims/M2/series`, the partial sums of the Fourier sine series of a square wave, a pluck and a strike: its tests check the coefficients, the Gibbs overshoot and its position, Parseval's identity and the mode energies. Its output is for M2 chapter 8.
- `sims/M2/fourier`, the discrete Fourier transform of sampled signals and of the hourly tide at Boston (`data/M1/boston-tide-2025`): its tests check the FFT against the direct sum, the inverse, Parseval's identity, one peak for a tone on a bin, the Hann window, aliasing, the reader of the record and the tidal lines O1, K1 and M2. Its output is for M2 chapter 9.
- `sims/M2/doppler`, the Doppler effect by counting crests, with a source and an observer on a line, a car that passes at a distance, a source faster than sound and the phone on a cord of the lab: its tests check the Doppler formula, the car of the worked example, the absence of a shift from a wind, the formula with the angle and the time of the fall, the Mach angle and each number of the analysis table of the lab. Its output is for M2 chapter 11, which now lists the program.
- `sims/M1/trajectory`, a ball in air by RK4 with no drag, linear drag and quadratic drag: its tests check the parabola, the exact path with linear drag, the range, time of flight, top, landing and best angle of a golf ball and a table tennis ball at 20 m/s and 45 degrees, the change of the range for half the step, and the terminal speeds and fall times of coffee filters. Its output is for M1 chapters 2 and 4.
- `sims/M1/collide`, collisions of two bodies on a line and in a plane, in the lab and in the centre-of-mass frame, and an event-driven gas of smooth hard discs: its tests check the momentum, the restitution, the energy loss and the split of the kinetic energy, the right angle of equal masses, the scattering angles, the largest lab angle, and a gas that keeps its momentum to rounding error and loses energy at each collision when e < 1. It also computes the worked examples of M1 chapters 5 and 7.
- M1 chapters 2 and 4 cite `sims/M1/trajectory` (the golf and table tennis balls with quadratic drag, and the coffee filters), in `04-projectiles-in-air.md` and `06-drag.md`, in English and Vietnamese. The `chapter.yaml` of chapter 4 names the program.
- `sims/M1/integrate-accel`, an accelerometer record integrated twice by the trapezoid rule: its tests check the exact result for a constant and a linear acceleration, the drift offset t^2/2 of an offset, the 30 m lift with an offset, with noise, with the offset from the mean of the rest and with the end correction, the order 2 of the error of a shake, and the random walk of white noise. Its output is for M1 chapter 1.
- M1 chapters 1 and 7 cite `sims/M1/integrate-accel` (the drift of an offset and the 30 m lift with an offset and noise) and `sims/M1/collide` (the frames of the carts, the largest scattering angle and the gas of 30 discs), in `06-sensor-data.md` and `04-collisions-in-2d.md`, in English and Vietnamese. Their `chapter.yaml` files name the programs.
- M2 chapter 10 cites `sims/M2/chain` (the drive of a chain of 400 beads below and above the cut-off) and `sims/M2/packet` (the width of a Gaussian packet against the formula of the chapter), in `01-dsp-phase-group.md` and `02-dsp-packets.md`, in English and Vietnamese.

### Fixed

- M1, Vietnamese: the `source_hash` of the `chapter.yaml` of chapters 2, 3, 5, 6, 8, 9 and 10 is the hash of the English file again. The only change in English since the old hashes was the page budget, which the Vietnamese files already had.
- M2 chapter 10, the piano example: Young's value of B at middle C is printed as 3.47e-4 (it was 3.5e-4), so his rule gives the printed results from the printed input: 2.1e-3 at A5 (2.2e-3 from the wire data, about 2 percent apart) and 9.8e-4 at C5. The octave problem now gives 10.7 cents (10.6 before), in English and Vietnamese.
- E1, Vietnamese: the `source_hash` of six files (the `chapter.yaml` of chapters 2, 3, 4, 5 and 8, and `05/solutions`) is the hash of the English file again. The Vietnamese files already had the new page budgets and the `\mu\mathrm{F}` of the solutions, so only the hash was behind.
- E1 chapter 13, Vietnamese: the `source_hash` of `chapter.yaml` is the hash of the English file again. The English file changed only its budget, from 28 to 52 pages, and the Vietnamese file already had the new budget.
- M1 chapters 7 and 12, Vietnamese: the `source_hash` of five files (`07/01`, `07/03`, `07/04`, `12/06` and `12/summary`) is the hash of the English file again. The Lean boxes of the last pull request changed both texts in the same way but left the old hashes, so the files showed as behind English.
- E1 chapter 8, the coil lab: the field on the axis of the coil falls fastest near z = R/2, by about 8 µT for each millimetre, not near z = R by 9 µT. The hint of the last exercise gives the series value 0.305 R and the exact value 0.314 R. The README of `sims/E1/biot-savart` gives the best 1 percent region as 0.502 R, the value in its summary.json.
- E1 chapter 5, the solutions: three formulas wrote the micro sign as a raw character in `\mathrm{µF}`. KaTeX rejects it in strict mode, so the site showed the source text. They now use `\mu\mathrm{F}`, in English and Vietnamese.
- `quantities.yaml`: M2 chapter 7 (Travelling waves and energy) has its entries for $A$ (amplitude of a wave), $\lambda$ (wavelength) and $\mu$ (mass per length of a string), as chapters 6, 8, 10 and 11 have. An entry of a chapter holds only in that chapter, so chapter 7 took $\mu$ and $\lambda$ of M1 (the coefficient of friction and the latitude, pure numbers) and $A$ as an area. The units check gave 21 false U003 warnings in the files 01, 02, 03 and 05 of the chapter.

### Changed

- The A1 plan, after review: Chapter 7 has no projection of the Sun through binoculars (the SDO images, and a pinhole image as the live option), and the safety rules say never to point binoculars or a telescope at the Sun; the sky labs of Chapters 1 and 4 have a northern option (Polaris) and a southern option (Crux), with the low Polaris of Vietnam; the Jupiter lab of Chapter 3 has a cloudy-night option with published positions; the FIRAS data of Chapter 12 have their source, file and licence.
- Constants typed by hand are now `\const` in E1, M1 and M2 (en, vi): the 6371 km, 6.371e6 m and 6.37e6 m of the Earth are `\const{R_E_mean}`, 6378 km in M1 chapter 12 is `\const[4]{R_E}`, and the values of epsilon_0, mu_0, mu_B, a_0, e, c, N_A, g and the standard atmosphere are `\const`. A round Earth uses the mean radius: the capacitance of the Earth (E1 chapter 5), the uniform ball and the air of M1 chapter 9. Four values that are not the constant have `phb:allow U008` with the reason. The period of the tunnel through the Earth in M2 chapter 1 is 5063 s, not 5064 s.
- `docs/quality.md` has a row for S013, a command in math that KaTeX of the site or the LaTeX of the PDF does not know, as `\cancel` or `\num`. Section 4 of `docs/content-format.md` names S013 for a command that is not in the math table of `phb`, from physics3-agent v0.1.4 on.
- The page budget of M2 chapter 12 (Superposition and interference) is now 44 pages, the pages of the draft build of the complete chapter, and the M2 volume budget is now 530 pages (510 before), in `content/` and in `i18n/vi/`. Section 2.3 of `docs/plan/volumes/M2.md` gives the reason. The lab of chapter 12 in the plan now uses one phone that drives two speakers, because two phones are not coherent.
- `docs/content-format.md`, section 6: `\unit{unit}`, a unit with no number in the LaTeX of the unit of `\qty`, as `$\unit{1/s}$`. phb writes it for the PDF, the EPUB and the site from physics3-agent v0.1.4 on. U005 now also names a `\unit` that does not parse or has no braces.
- The page budget of E1 chapter 12 (Maxwell's equations) is now 62 pages, its estimated 61 pages with the new figures rounded up to an even number, and the E1 volume goes from 758 to 776 pages, in `content/` and in `i18n/vi/`. Section 2.3 of `docs/plan/volumes/E1.md` gives the reason. The figures stay.
- Breaking: the home of `luminosity` moves from `A1/07-the-sun-as-a-star` to `A1/04-light-and-telescopes`, where the inverse square first needs it; `parsec` gains the prerequisite `astronomical-unit`. No text uses these homes yet.
- The page budget of E1 chapter 10 (Faraday's law) is now 60 pages, its measured 59 pages rounded up to an even number, and the E1 volume goes from 756 to 758 pages, in `content/` and in `i18n/vi/`. Section 2.3 of `docs/plan/volumes/E1.md` gives the reason. The figures stay.
- `docs/quality.md`, section 1: the check Math, S012 of phb v0.1.4: a character in math that KaTeX does not take with the strict settings of the site, as the µ of `\mathrm{µF}`, is a fault.
- The page budget of M2 chapter 11 (Waves in two and three dimensions) is now 42 pages, the pages of the draft build of the complete chapter, and the M2 volume budget is now 440 pages (406 before; the plan already gave 40 pages to chapter 2), in `content/` and in `i18n/vi/`. Section 2.3 of `docs/plan/volumes/M2.md` gives the reason. The figures and the lab stay; only repetition is cut.
- The page budget of E1 chapter 7 (The magnetic field) is now 62 pages, the pages that `phb` counts for the complete chapter, and the E1 volume goes from 748 to 756 pages, in `content/` and in `i18n/vi/`. Section 2.3 of `docs/plan/volumes/E1.md` gives the reason.
- M1 chapter 3, section 3.3 (en, vi): one Lean box. The box on `law:newton-second` now says what Lean checks for `prop:zero-force-motion`, and the box on the proposition is gone, as docs/lean.md §6 asks. The vi glossary gets six terms of chapter 3: interaction pair, partner of a force, rider, drag area, midpoint method and sensor offset.
- The page budget of M2 chapter 10 (Dispersion) is now 44 pages, the pages that `phb` counts for the complete chapter, and the M2 volume goes from 386 to 406 pages, in `content/` and in `i18n/vi/`. Section 2.3 of `docs/plan/volumes/M2.md` gives the reason. The figures stay; only repetition is cut.
- The names in `quantities.yaml` are plain words with no formula: ten names lose their LaTeX (as "coefficient of quadratic drag" and "imaginary unit"). The symbols do not change.
- `docs/content-format.md`, section 6: U008 reads a unit word after a number (`$2000$ N`), and the dimension check does not; the names of `quantities.yaml` have no formula.
- The page budgets of M1 and E1 come from the measured pages: each complete chapter has the pages of its last build rounded up to an even number, and each chapter that is not complete has its first budget times 1.8 (or its measured pages, if they are more). M1 goes from 480 to 710 pages and E1 from 460 to 748, in `content/` and in `i18n/vi/`. Sections 2.3 of `docs/plan/volumes/M1.md` and `E1.md` give the reason. `phb check` gives no B001 fault now.

## [0.1.5] - 2026-12-20

### Added

- E1 chapter 3, Gauss's law, has its second part: conductors, the divergence, the ice pail lab, the misconceptions and the end files (#333).
- E1 chapter 4, Potential and energy, has its second and third parts: continuous charges and energy (#342), then Laplace's equation, relaxation and the sharp point, the tray lab and the misconceptions (#352).
- E1 chapter 5, Conductors, capacitors and dielectrics, has its first two parts: conductors, images, capacitance and combinations (#334), then energy, dielectrics and the lab (#362).
- E1 chapter 7, The magnetic field, has its first part: the field, charges in B and the force on a current (#340).
- E1 chapter 8, Sources of the magnetic field, has the Biot-Savart law, Ampère's law, the solenoid and the toroid (#356), then the Helmholtz coil, the MRI magnet, the home lab and the misconceptions (#357).
- E1 chapter 9, Magnetism in matter, has its first part: magnetic dipoles, magnetization and H, dia- and paramagnetism (#360).
- E1 chapter 13, Electromagnetic waves, has its first part: the wave equation, plane waves, polarization and the Poynting vector (#372).
- M1 chapter 2, Motion in two and three dimensions, has its third part: relative motion, the salad spinner lab and the misconceptions (#337).
- M1 chapter 7, Collisions, has its second part: collisions in two dimensions, real collisions, the labs and the misconceptions (#332).
- M1 chapter 9, Angular momentum, has its second part: precession, L not parallel to omega, the length of the day, the IERS lab and the misconceptions (#323), and the figures of the rate and the nutation from `sims/M1/top` (#336).
- M1 chapter 10, Statics, has its second part: the ladder, stability, the lab, the misconceptions and the end files (#320).
- M1 chapter 12, Orbits, has its third part: two bodies, orbital energy, satellites, the labs and the misconceptions (#339).
- M1 chapter 13, Accelerated frames, has its second part: the centrifugal and Coriolis forces on the Earth, the limits and the labs (#338).
- The back matter of M1: the answers to the test Are you ready? (#355), the table of the constants (#359) and the index marks of chapters 1 to 13 (#370).
- Lean boxes in M1 chapters 8, 9, 11 and 13 (#329, #330, #348, #350, #351).
- The plan and the skeleton of M2: the volume plan, `volume.yaml` (draft), the front matter, the answers and the concepts, in English and Vietnamese (#369). M2 has no chapter yet, so it has no book.
- `lean/book.json` from physics3-lean v0.0.6, with 49 ties of M1: the acceleration of a rolling body of chapter 8, the potential energy of gravity of chapter 11, the frame that accelerates without turning, the derivative and the acceleration in a rotating frame and the tidal acceleration of chapter 13, and the ties of v0.0.5. `EDITION` pins physics3-lean v0.0.6 (commit 477ec0a).
- `lean/book.json` from physics3-lean v0.0.5, with 43 ties of M1: the torque law and the conservation of angular momentum of a system of particles of chapter 9, the shell theorem of chapter 11, and the ties of v0.0.4. The tie of `orbit_dimensions` to `der:orbit-units`, which is no label of the text, is gone. `EDITION` pins physics3-lean v0.0.5 (commit d7a2901).
- `sims/E1/laplace`, an SOR solver of Laplace's equation on a grid with fixed electrodes: its tests check it against the exact coaxial cylinders (error of order h^2) and the capacitance of two thin strips in free space against a method-of-moments solve. The figures `e1-04-sharp-point` (the field is strongest at a sharp point) and `e1-05-capacitor-fringe` (the fringe field and the charge on the two faces of a plate) draw its output (en, vi).
- `sims/M1/top`, a heavy symmetric top (the bicycle wheel of `ex:bicycle-wheel-precession`) integrated in its Euler angles by RK4: its tests check the conserved energy and momenta, and the nodding and the mean precession rate against the exact integrals. Its output has the mean precession rate against the spin, next to M g d/(I3 omega3), and the nodding path of the axle for the figures of M1 chapter 9.
- `sims/E1/rc`, the charge and the discharge of a capacitor through a resistor by RK4, with a step source and a square-wave source: its tests check it against V0 (1 - e^{-t/RC}), the energy split (half of the work of the source to the capacitor and half to the resistor) and the steady state of the square wave. Its output has the voltage, the current and the energies for E1 chapter 6 and the Arduino RC lab.
- `scripts/prebuild.sh` builds the books of main into the book store of phb, so that a release takes them from the store. `docs/releasing.md` says when and where to run it.
- `sims/E1/cyclotron`, a charge in a uniform magnetic field and in crossed electric and magnetic fields, moved by the Boris push: its tests check the radius m v/(qB), the period 2 pi m/(qB), the constant speed, the drift speed E/B, the straight path of the velocity selector and the height of the cycloid. Its output has the circle, the helix and the crossed-field paths for E1 chapter 7.
- `sims/E1/biot-savart`, the magnetic field of a loop, of a finite solenoid and of a Helmholtz pair by the law of Biot and Savart: its tests check the axis formulas, the field off the axis of a loop against the complete elliptic integrals, and the centre field and the uniform region of the Helmholtz pair. Its output has the axis and (r, z) maps of the three sources and a scan of the spacing of the pair for E1 chapter 8.

### Changed

- E1 chapters 1 and 2 write their units as `\qty{}{}` and their constants as `\const{}` (#325, #326), with a temperature T for chapter 2 (#349). The front matter of E1 has the Vietnamese title Điện học và từ học (#322).
- M1 chapter 10 writes its units as `\qty{}{}` and g as `\const{g}`, with F_f, F_w and ℓ for the ladder (#347).
- The reviews of M1 chapter 3 (#345) and chapter 8 (#346): physics, clarity, cuts of repetition and figures.
- `EDITION` pins physics3-agent v0.1.2 (#373): the moving figures of the site (`interactive/`), a planned moving figure is a K006 warning, `status: draft` in `volume.yaml`, `phb check --summary`, marked symbols and vectors in components in the units check, and `phb build --draft`. E1 has `status: draft`, so an open reference in E1 is R010, a warning, until the minor release of E1. M1 has no `status`: all its chapters are written, so an open reference in M1 is R002, a fault.

### Fixed

- M1 chapter 1 takes the splits of Bolt from the IAAF report, as chapter 3 does (#353).
- M1 chapter 9 settles the doubts #310 and #311 (#351), and M1 chapter 12 the doubts on the moons of Jupiter, the pendulum lab and the Jupiter gap (#354).
- E1 chapter 2 settles the Thomson table (#282) and cites the model of the can-meter (#283) (#371). E1 chapter 4 settles the doubts on the electrode drop, corona onset, the breakdown field, the size of the electron and the Madelung constant (#366).
- E1: the field at the Bohr radius, V_z on the axis and the moles of water (#375).
- E1 chapter 8 writes the microtesla as `\mu T` in `\qty{}{}`, in English and Vietnamese. phb cannot read `\micro T`, so it left the macro as it was and the build of E1 stopped in Tectonic.

## [0.1.4] - 2026-12-20

### Added

- E1 chapter 4, Electric potential, has its first part: work, potential and equipotentials (#309).
- M1 chapter 8, Rotation, has work in rotation, rolling, translation with rotation, the labs, the misconceptions and the end files (#312).
- M1 chapter 11, Gravitation, has the potential energy, g on the Earth, the Cavendish experiment and the labs (#314).
- E1 chapter 3, Gauss's law, has its first part: flux, Gauss's law and the use of symmetry (#297).
- M1 chapter 3, Newton's laws, has the labs, the misconceptions, the notation of shelf M, the computed examples and the Lean boxes (#301).
- M1 chapter 13, Accelerated frames, has its first part: linear acceleration, the equivalence principle, tides and rotating frames (#300).
- `sims/M1/precession`, an orbit under the force -k/r^2 - c/r^3 by velocity Verlet: its tests check the path against the exact orbit of the Binet equation and the turn of the perihelion, 2 pi (1/gamma - 1) in each orbit. The figure `m1-12-precession` (en, vi) draws its output: the rosette of 12 orbits and the angle of each perihelion (#295).
- `sims/M1/hohmann`, the Hohmann transfer from a circular orbit 300 km up to the geostationary orbit: the burns by vis-viva, then the flight by velocity Verlet, whose apogee, time and second burn agree with the plan. The figure `m1-12-hohmann-geo` (en, vi) draws the flight to scale (#298).
- `lean/book.json` from physics3-lean v0.0.4, with 41 ties of M1: the moment of inertia of a uniform solid ball and the parallel axis theorem of chapter 8, and the ties of v0.0.3. `EDITION` pins physics3-lean v0.0.4 (commit dae4bae) (#302).
- `sims/M1/foucault`, the Foucault pendulum of the Pantheon by RK4: its tests check the path against the exact solution and the turn of the plane of the swing, Omega sin(phi), 11.33 degrees per hour in Paris. The figure `m1-13-foucault-path` (en, vi) draws its output: the path over 8 periods with the rotation 200 times larger, and the angle of the plane over 24 hours (#303).
- `sims/M1/slip-roll`, a solid ball that starts down a slope with no spin, slides, then rolls: its tests check the end of the slip against the formulas and the energy lost to friction over the sliding distance. The figure `m1-08-slip-then-roll` (en, vi) draws its output: v and omega R, and the energies (#305).
- E1 Electricity and magnetism has its first text: chapter 1, Charge, in English and Vietnamese, with two fixes to the front matter (#265), and chapter 2, The electric field: the field, the field lines, the dipole, continuous charge, motion in a field, a dipole in a field, the can-meter lab and the misconceptions (#270, #290).
- M1 chapter 2, Motion in space, has projectiles in air, circular motion, the answers, the Lean boxes and the Vietnamese alt text (#288).
- M1 chapter 4, Everyday forces, has forces in circles, the two labs, the misconceptions, the end figures and the raindrop data set (#263).
- M1 chapter 7, Collisions, has its first part: collisions in one dimension, restitution and the centre-of-mass frame (#268).
- M1 chapter 8, Rotation, has its first part: angular quantities, the moment of inertia, the axis theorems and torque (#266).
- M1 chapter 9, Angular momentum, has its first part: the angular momentum of a particle and of a system, the energy, and the swivel chair lab (#277).
- M1 chapter 10, Statics, has its first part: equilibrium, the centre of gravity, levers and beams (#275).
- M1 chapter 11, Gravitation, has its first part: the Moon test, the law of gravitation and the shell theorem (#289).
- The notation of shelf E in the form of `notation/M.yaml`, and the quantities of E1 chapter 1 (#281) and the symbols of E1 chapter 2 (#291).
- `lean/book.json` from physics3-lean v0.0.3, with 39 ties of M1: the new ties of chapters 1, 2, 3, 5 and 6 (constant acceleration, the projectile, the laws of Newton, momentum and energy) and the ties of v0.0.2. `EDITION` pins physics3-lean v0.0.3 (commit 952e766) (#269).
- `docs/figures.md`, the guide to the figure programs and the physics helpers of `phb.figlib.physics` (physics3-agent), with an example and a picture of each helper; the samples in `figs/Z0/`, six of them with Vietnamese labels from sidecars in `i18n/vi/figs/Z0/` (#8).
- `sims/`, the Go module `github.com/tamnd/physics3-handbook/sims` of the simulations, one folder for each simulation with its program, its test and a README. The first simulation is `sims/M1/orbit`, the two-body problem by velocity Verlet: its test keeps the energy and the angular momentum to 1 part in 10^8 over 1000 orbits, and its CSV and JSON output is drawn in `figs/Z0/z0-orbit-drift.py`. `scripts/ci.sh` runs gofmt, go vet and go test on `sims/` (`--no-go` skips them), and CI installs Go from `sims/go.mod` (#7).
- The Go step of `scripts/ci.sh` checks `examples/` (the code of the worked examples) as well as `sims/`: gofmt, go vet and go test in each module.
- `docs/releasing.md`: when to cut a patch release and a minor release, the files of a release, and the commands.

### Changed

- M1 chapters 1, 5 and 6 write their units as `\qty{}{}` and g as `\const{g}`, with Lean boxes, and chapter 6 has the ISO symbols of friction (#306, #307, #308).
- `EDITION` pins physics3-agent v0.1.1 (#292): the books have the rust accent of the site, the EPUB passes epubcheck, the units and the computed examples are checked, and `phb release --remote` builds the books on a server.
- The content format has units, constants and computed examples: `\qty{}{}`, `\const{}` and the checks of phb v0.1.1 (#273).
- The constant g of the handbook, and the symbols of M1 that `quantities.yaml` did not have (#272). The friction force of shelf M is F_f in the notation (#278).

### Fixed

- The review of M1 chapter 4 (#313).
- M1 chapter 2 names the salad spinner lab in words, not with `@lab:salad-spinner`: the lab is not written yet, and M1 has a folder for each chapter now, so the open reference is a fault (R002) and not a warning.
- The pictures of the ten figures of E1 chapter 2, part 2, in English and Vietnamese, which #290 did not commit (F003, P001).
- The review of M1 chapter 12: the scale of Mars, the third law in the data, the period of the Moon and the labels of the figures (#294). The alt text of the Mars figure has no banned word (#296).
- M1 chapter 4 has the units pass and the ISO symbols of friction, in English and Vietnamese (#299).
- The review of M1 chapter 1: the error bars of the Bolt data, the rounding, the pointers, the labels of the figures and the Vietnamese terms (#264).
- The review of M1 chapter 5: rounded sums, the durations of the labs, the high jumper, the force of a jet, the labels of the figures and the Vietnamese terms (#274).
- M1 chapter 4 says plainly that the two lab records are simulated (#271).

## [0.1.3] - 2026-12-18

### Added

- The PDF and EPUB books of M1 Mechanics, in English and Vietnamese, as files of the release, built by physics3-agent 1d5f2e9. The Vietnamese books are a draft translation.
- M1 chapter 1, Describing motion, has the Bolt data set, a lab problem, the concepts and where the chapter goes (#245).
- M1 chapter 5, Momentum, has the AS-506 data set, the frame of the Saturn V speeds, a lab problem and where the chapter goes (#253).
- M1 chapter 12, Orbits, has its problems, the solutions with answers, the summary, the notes and the Vietnamese alt text (#262).
- The content format has the answers of the problems and the alt text of the figures (#246).

### Changed

- The figures have the rust accent of the site (#261).
- The normal force is F_N in `quantities.yaml` (#229).

### Fixed

- The review of M1 chapter 6: physics, figures and Vietnamese (#251).

## [0.1.2] - 2026-12-18

### Added

- M1 chapter 1, Describing motion, is complete: motion from acceleration, free fall, sensor data, an answer block for each problem, two phone labs, the misconceptions and the Vietnamese alt text (#230, #233, #238).
- M1 chapter 3, Newton's laws, has sections 3.4 to 3.6 (#235). M1 chapter 4, Everyday forces, has springs, tension and drag (#236).
- M1 chapter 5, Momentum, is complete: changing mass, the rocket equation, jets and streams, a home lab and a data lab (#237).
- M1 chapter 6, Work and energy, is complete: energy diagrams, power, the energy of systems, two labs and the misconceptions (#234).
- `lean/book.json`, the asset `book.json` of physics3-lean v0.0.2, with the 16 ties of M1: the harmonic oscillator of chapter 4 and Kepler's laws of chapter 12. `EDITION` pins physics3-lean v0.0.2 (commit 0b429e6) (#231).

### Changed

- `EDITION` pins physics3-agent v0.1.0 (#232).

## [0.1.1] - 2026-12-18

### Added

- M1 chapter 1 has its first part and its end files (#218, #225, #226). The first parts of chapters 2 to 6 are in (#228, #222, #224, #227, #221).
- M1 chapter 12, Orbits, the sample chapter, has its first part: Kepler's laws, central forces, the effective potential and the shape of the orbit (#223).

### Changed

- The content format names the shared counter of experiments, labs and simulations (#220).

## [0.1.0] - 2026-12-17

### Added

- The plan of Physics 3.0 in `docs/plan/`, with the roadmap shelf files and the tools `catalogue.py`, `regen.py` and `relink.py` (#1).
- `roadmap.yaml`, the catalogue of the 181 volumes of the roadmap, with `tools/roadmap_export.py` that exports and checks it, and `docs/roadmap.md` that explains it (#1).
- The repository files: README, CONTRIBUTING, SECURITY, this changelog, the templates for pull requests and issues (chapter, doubt, fix, safety), and Dependabot for the GitHub Actions (#2).
- `EDITION` with the pins of physics3-agent v0.0.1, Mathlib v4.36.0, Lean `leanprover/lean4:v4.36.0` and the commit of math3-handbook whose `roadmap.yaml` the Math 3.0 codes are checked against. The pins of physics3-lean and Physlib wait for the first release of physics3-lean (#2).
- `scripts/ci.sh`, which runs the checks of the roadmap and the dash check, and `phb check` when the switch `PHB_CHECK` is on, and the workflow `.github/workflows/ci.yml` that runs it (#2).
- The docs for writers: `docs/writing.md`, `docs/content-format.md`, `docs/quality.md`, `docs/languages.md` and `docs/lean.md`, from those of Math 3.0 with the rules for units, constants, labs, safety, data and simulations (#3).
- The figure bar for each level in `docs/plan/roadmap/levels.md` and `docs/writing.md`: at least one figure on every page up to the undergraduate level, and figure rules for every level (#3).
- The registries: `content/series.yaml` with the 181 volumes and their slugs, generated and checked by `tools/roadmap_export.py`; `concepts/<shelf>.yaml` with the first core concepts of the 12 shelves; `refs/` with the main sources of M1; `style/banned.yaml` from Math 3.0 with the physics groups; `i18n/languages.yaml` with English and Vietnamese; and `i18n/vi/glossary.yaml` with the Vietnamese terms of mechanics, of M1 chapter 12 Orbits and of the registered concepts (#4).
- The phb step of CI is on: `scripts/ci.sh` installs physics3-agent v0.0.1 and runs `phb check`. `EDITION` pins physics3-lean v0.0.1 (commit 3198479), Physlib 7d98388 (tag v4.36.0) and Mathlib v4.36.0 (#2).
- `constants.yaml`, with the seven defining constants of the SI, the CODATA 2022 values from the NIST table, two adopted values and the nominal values of the IAU, each with its source and version; and `quantities.yaml`, with the first quantities of M1, each with its dimension, SI unit and home. The header of each file gives its fields (tamnd/physics3-agent#5, tamnd/physics3-agent#6).
