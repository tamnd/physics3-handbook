# Shelf F: Foundations and methods

Shelf F holds the tools and the context that every other shelf uses: estimation and dimensional analysis, measurement and uncertainty, the mathematical methods of physics, computation in Go, the analysis of data, experimental technique, the history and philosophy of physics, and the practice of research. It does not hold the physics of any one field. The first year has three volumes of the core: F1 Estimation, Scaling and Dimensional Analysis, F2 Measurement and Uncertainty and F3 Mathematical Methods for Physics I. Year 2 adds F4 Mathematical Methods for Physics II, F5 Computational Physics, F6 Data Analysis for Physicists and F7 History of Physics to 1945, and year 3 adds F8 Experimental Methods and Instrumentation. Eight graduate volumes follow: F9 Symmetry and Geometry for Physicists and F10 Asymptotics, Perturbation and Green's Functions for theory, F11 Large-Scale Scientific Computing and F12 Machine Learning for Physics for computation, F13 Philosophy of Physics and F14 History of Physics since 1945 for context, F15 Doing Research in Physics for the reader who wants to read, reproduce and publish, and F16 How People Learn Physics, the results of physics education research. One research volume ends the shelf: F17 Research in Physics Education. Four rules shape the shelf. The methods volumes (F3, F4, F9, F10) do not repeat Math 3.0: each chapter teaches a method through physics problems and names the math3 volume that proves the result. The computing volumes (F5, F11, F12) use Go as the house language, and every program states the known solution that it is checked against. The data volumes (F2, F6) work with real, published data from the first page. The history volumes (F7, F14) work from primary sources, and the reader reproduces a result of each period from its original numbers. The shelf opens many others: F4 opens M3, E4 and Q3; F6 opens F8, F11, F12, F15, F16, A7, A9, A11, A12 and B10; F8 opens H6 and A4; F10 opens C3; F9 opens R3 and H3; F11 opens R7, C9, C14, H10 and B11.

## Summary

| Code | Title | Level | Year | Pages | Milestone |
| --- | --- | --- | --- | --- | --- |
| F1 | Estimation, Scaling and Dimensional Analysis | undergraduate | 1 | 260 | The Buckingham pi theorem, and Taylor's estimate of the Trinity yield |
| F2 | Measurement and Uncertainty | undergraduate | 1 | 300 | A full GUM uncertainty budget, checked by Monte Carlo, for a real measurement of g |
| F3 | Mathematical Methods for Physics I | undergraduate | 1 | 450 | Gauss's divergence theorem used on fields, and normal modes as eigenvectors |
| F4 | Mathematical Methods for Physics II | undergraduate | 2 | 500 | Boundary-value problems of physics solved by separation and special functions |
| F5 | Computational Physics | undergraduate | 2 | 400 | The 2D Ising critical temperature from a Go Monte Carlo, checked against Onsager |
| F6 | Data Analysis for Physicists | undergraduate | 2 | 360 | The Higgs boson peak found in CERN open data, with a likelihood and its significance |
| F7 | History of Physics to 1945 | undergraduate | 2 | 400 | Ten key results reproduced from their original data |
| F8 | Experimental Methods and Instrumentation | undergraduate | 3 | 420 | A home Kibble balance with an SI-traceable uncertainty budget |
| F9 | Symmetry and Geometry for Physicists | graduate | | 500 | Representations, bundles and the Chern number of a band |
| F10 | Asymptotics, Perturbation and Green's Functions | graduate | | 420 | Divergent series summed: Borel and resurgence for the anharmonic oscillator |
| F11 | Large-Scale Scientific Computing | graduate | | 450 | A verified parallel solver that scales to many cores |
| F12 | Machine Learning for Physics | graduate | | 420 | A neural-network ground state checked against exact diagonalization |
| F13 | Philosophy of Physics | graduate | | 380 | The measurement problem and the arrow of time stated precisely |
| F14 | History of Physics since 1945 | graduate | | 420 | Big science and the Standard Model from archives and oral histories |
| F15 | Doing Research in Physics | graduate | | 300 | A published result reproduced from open data and shared openly |
| F16 | How People Learn Physics | graduate | | 350 | Hake's gains on the Force Concept Inventory reproduced from published data |
| F17 | Research in Physics Education | research | | 350 | A study of your own, from question to paper |

Totals: 17 volumes, 6,680 pages. Undergraduate: 8 volumes, 3,090 pages (year 1: 3 volumes, 1,010 pages; year 2: 4 volumes, 1,660 pages; year 3: 1 volume, 420 pages). Graduate: 8 volumes, 3,240 pages. Research: 1 volume, 350 pages.

## Undergraduate

### F1 Estimation, Scaling and Dimensional Analysis

```yaml
code: F1
title: Estimation, Scaling and Dimensional Analysis
slug: estimation-scaling-and-dimensional-analysis
shelf: F
level: undergraduate
year: 1
prereqs: [S15]
math3: [math3:A1]
pages: 260
physh: ["General Physics"]
status: planned
```

**Why read it.** A physicist can often give the answer to within a factor of three before any calculation: how many piano tuners work in a city, how high an animal can jump, how much energy a bomb releases. In this volume you learn how. You use estimation, the units of a problem and the scaling of laws to get answers fast, and you check each answer against real data. The same skills let you see a wrong result at once.

**Milestone.** The Buckingham pi theorem, stated and used, with the energy of the first atomic explosion estimated from the published photographs of its fireball as G. I. Taylor did in 1950, and the result compared with the published yield.

**Chapters.** 1 Fermi problems: how many grains of sand are on a beach? Breaking a problem into factors, and why the errors of a product partly cancel. 2 Orders of magnitude in nature: how large is everything? The scales of length, time, mass and energy from the Planck length to the universe. 3 Units and dimensions: what can the units of a problem tell you? Base quantities, dimensional homogeneity and the SI system as a tool. 4 Dimensional analysis: what is the period of a pendulum without solving any equation? Rayleigh's method with worked physics problems. 5 The Buckingham pi theorem: how many dimensionless groups does a problem have? The theorem as linear algebra (rank and nullity), with the dimension matrix. 6 Similarity and models: how can a small model predict a large system? The Reynolds, Froude and other numbers as the basis of model tests. 7 Scaling laws: why can an ant lift many times its weight and an elephant cannot? Surface and volume scaling, Galileo's square-cube law and its limits. 8 Scaling in biology: why does metabolism grow as mass to the power 3/4? Kleiber's law from published data and the debates about its cause. 9 Power laws in data: how do you find an exponent and its uncertainty? Log-log plots, fits and the traps of power-law fitting. 10 Self-similar solutions: what does a blast wave look like? The Taylor-Sedov solution, diffusion and other similarity solutions. 11 Estimation with physics: how large is the biggest mountain on the Earth? Estimates from atomic, material and planetary physics (Weisskopf's method). 12 Checking answers: how do you know a result is wrong? Limiting cases, symmetry, units and order of magnitude as a habit.

**Experiments.** Home labs: (1) a pendulum timed with phyphox at five lengths, with the exponent of the period found from a log-log fit and compared with the value from dimensional analysis; (2) the time for water to drain from bottles with holes of different size, with the exponent of the hole diameter found and explained; (3) balls of crumpled paper of several sizes, with the mass against the diameter showing a fractal exponent of about 2.5 as in the published work; (4) drops from a dropper weighed on a kitchen scale, with the drop size compared with the capillary length; (5) a Fermi estimate (for example, the number of litres of water used by a city) checked against open data from a city water utility or a national statistics office. Real data: G. I. Taylor's 1950 papers in the Proceedings of the Royal Society with the photographs of the Trinity explosion (radius against time); Kleiber's 1932 data on the metabolic rates of mammals and later compilations; the masses and heights of the highest mountains of the planets from NASA fact sheets; occupation counts from the United States Bureau of Labor Statistics for the piano-tuner problem.

**Simulations.** `buckingham`: finds the dimensionless groups of a problem from the null space of the dimension matrix (Gonum); the checks are the pendulum, the drag on a sphere and the blast wave, where it gives the known groups. `fermi`: propagates log-normal uncertainties through a Fermi estimate by Monte Carlo; the check is the analytic result for a product of independent log-normal factors. `powerfit`: fits power laws by least squares on log scales and by maximum likelihood; on synthetic data with a known exponent both recover it, and on heavy-tailed data the log-log fit fails as the literature warns. `blast`: fits the Taylor-Sedov law to the Trinity radius-time data; the fitted exponent is 2/5 within its uncertainty.

**Sources.** Mahajan, *Street-Fighting Mathematics* (2010); Weinstein and Adam, *Guesstimation* (2008); Barenblatt, *Scaling* (2003); Bridgman, *Dimensional Analysis* (1922).

**Lean.** Physlib has a units library: dimensions as a group, the ISQ (International System of Quantities) bridge, the choices of SI units, and quantities with a dimension attached. It is the base of the dimensional analysis of this volume: each Lean box states a formula with its dimensions and Lean checks the homogeneity. Mathlib has the rank-nullity theorem, so the Buckingham pi theorem (the number of dimensionless groups is the number of variables minus the rank of the dimension matrix) is a short Lean box. Estimation and the scaling laws of biology are empirical, so they have little support.

**Links.** Math 3.0: math3:A1 (rank and null space, for the pi theorem), math3:N1 (logarithms and power functions), math3:P2 (fitting, for chapter 9). Opens: dimensional reasoning on every shelf, in particular M5, B1 and A1.

### F2 Measurement and Uncertainty

```yaml
code: F2
title: Measurement and Uncertainty
slug: measurement-and-uncertainty
shelf: F
level: undergraduate
year: 1
prereqs: [S23]
math3: [math3:P1]
pages: 300
physh: ["General Physics"]
status: planned
```

**Why read it.** A measurement without an uncertainty is not a result. In this volume you learn the method that laboratories and national metrology institutes use: the GUM (the Guide to the Expression of Uncertainty in Measurement). You learn to build an uncertainty budget, to propagate uncertainties, to fit a straight line by least squares and to test whether a model fits. Each method is used on your own measurements and on real data, including the measurements of the constants of nature.

**Milestone.** A full GUM uncertainty budget for a measurement of g with a phone (Type A and Type B components, sensitivity coefficients, correlations and an expanded uncertainty), checked by a Monte Carlo propagation as in the supplement JCGM 101, and compared with the local value of g from a gravity model.

**Chapters.** 1 Why measure: what does it mean to know a quantity? The SI and its 2019 redefinition, in which seven constants such as h, e and k have exact values. 2 Reading an instrument: what does a scale or a display tell you? Resolution, calibration, Type B uncertainty and rectangular distributions. 3 Repeated measurements: how much better is the mean of ten readings? Mean, standard deviation, standard error and Type A uncertainty. 4 Distributions: why are so many errors Gaussian? The Gaussian, uniform and Poisson distributions, with counting experiments, and the central limit theorem by simulation. 5 The uncertainty budget: what are all the sources of uncertainty in a measurement? The GUM method from the measurement model to the combined standard uncertainty. 6 Propagation of uncertainty: how does the uncertainty of a length change the uncertainty of g? The law of propagation with sensitivity coefficients, and where the linear approximation fails. 7 Correlation: what if two inputs share an error? Covariance, correlation coefficients and their effect on the result. 8 Combining measurements: what is the best value from several experiments? The weighted mean, the test of consistency and the Birge ratio. 9 Fitting a straight line: how do you find a slope and its uncertainty? Linear least squares with weights, the covariance of the parameters, and residuals. 10 Goodness of fit: does the model describe the data? The chi-square statistic, degrees of freedom and the reading of residual plots. 11 Monte Carlo propagation: what if the model is not linear? The method of JCGM 101 and coverage intervals from simulated distributions. 12 Systematic errors and the history of constants: why did measured constants move by more than their uncertainties? Unknown systematics, the record of past measurements and the case of the neutron lifetime. 13 Reporting a result: how do you write it so that others can use it? Significant figures, the lab notebook, plots with error bars, and the expanded uncertainty with its coverage factor.

**Experiments.** Home labs: (1) g from a phone pendulum (phyphox), with the full GUM budget of the milestone; (2) g from free fall with the phyphox acoustic stopwatch, and the two values combined by a weighted mean and tested for consistency; (3) the density of a coin from its mass on a kitchen scale and its dimensions from a ruler and a caliper, with correlated and uncorrelated inputs; (4) the decay of the sound of a bell or glass recorded with phyphox, fitted by least squares on a log scale, with the residuals examined; (5) counting statistics with a phone camera in the dark (hot pixels) or with a cheap Geiger counter kit near a known source such as potassium-rich salt substitute, with the Poisson distribution tested; (6) the period of a spring with the Type B uncertainty of the phone's clock and sampling rate. Real data: the CODATA 2022 adjustment of the fundamental constants (Mohr and colleagues, Reviews of Modern Physics 2025, and the NIST constants web pages), with the measured values of the Newtonian constant G and their spread; Michelson's 1879 measurements of the speed of light and Cavendish's 1798 measurements, as tabulated by Stigler (1977); the history of recommended values of physical constants studied by Henrion and Fischhoff (American Journal of Physics 1986); the neutron lifetime from bottle experiments (about 878 seconds) and beam experiments (about 888 seconds), as compiled by the Particle Data Group; the NIST Uncertainty Machine, used to check the reader's own propagation.

**Simulations.** `budget`: computes a GUM budget from a measurement model by numerical sensitivity coefficients; the check is the analytic propagation for the pendulum. `mcprop`: Monte Carlo propagation in the manner of JCGM 101; for a linear model it agrees with the law of propagation, and for the examples of JCGM 101 it reproduces the published coverage intervals. `linfit`: weighted linear least squares with the covariance matrix of the parameters; the checks are the certified values of the NIST Statistical Reference Datasets for linear regression (for example the Norris and Pontius sets). `chisq`: simulates many experiments and histograms their chi-square values; the histogram follows the chi-square distribution with the right number of degrees of freedom. `wmean`: the weighted mean and the Birge ratio of the measurements of G; the spread is larger than the stated uncertainties, as CODATA reports. `poisson`: counting statistics; the variance equals the mean.

**Sources.** Taylor, *An Introduction to Error Analysis* (2nd edition, 1997); Hughes and Hase, *Measurements and their Uncertainties* (2010); Joint Committee for Guides in Metrology, *Evaluation of measurement data: Guide to the expression of uncertainty in measurement* (JCGM 100:2008), with its supplement JCGM 101:2008; Bevington and Robinson, *Data Reduction and Error Analysis for the Physical Sciences* (3rd edition, 2003).

**Lean.** The law of propagation is a first-order Taylor expansion, which Mathlib can state and bound. The normal equations of least squares are an orthogonal projection, which Mathlib has in inner product spaces; a Lean box proves that the least-squares solution minimizes the sum of squares. Mathlib has expectation, variance and independence, so the variance of a mean of independent readings and the minimum variance of the weighted mean are Lean boxes. Physlib's units library checks the SI dimensions of each measurement model. The GUM's treatment of Type B uncertainty is a convention, not a theorem, so it has little support.

**Links.** Math 3.0: math3:P1 (probability), math3:S22 (statistics at school level), math3:P2 (statistics), math3:A1 (least squares as linear algebra), math3:C13 (Monte Carlo methods). Opens: F6, and the uncertainty analysis of every lab in the handbook.

### F3 Mathematical Methods for Physics I

```yaml
code: F3
title: Mathematical Methods for Physics I
slug: mathematical-methods-for-physics-i
shelf: F
level: undergraduate
year: 1
prereqs: [S15]
math3: [math3:N1, math3:A1]
pages: 450
physh: ["General Physics"]
status: planned
```

**Why read it.** Physics uses mathematics as a tool, and you need the tool before the courses that use it. This volume teaches the methods of the first year: vectors, series, integrals in several dimensions, vector calculus, matrices, eigenvalues, differential equations and Fourier series. Each method comes from a physics problem and is used on one. The proofs are in Math 3.0, and each chapter names the volume where you can find them; here you learn to use the methods with skill.

**Milestone.** Gauss's divergence theorem used to compute the flux of a real field (the field of a magnet mapped with a phone), and the normal modes of a coupled system found as the eigenvectors of a matrix and checked against a measurement.

**Chapters.** 1 Vectors and complex numbers: how do you add forces and describe a rotation? Vector algebra, dot and cross products, and complex numbers for oscillations (proofs: math3:S23). 2 Derivatives and series: why is a small-angle pendulum simple? Taylor series, small-parameter expansions and the error of a truncated series (proofs: math3:N1). 3 Integrals: how much work does a variable force do? Substitution, parts, improper integrals and the Gaussian integral, with work, centre of mass and probability (math3:N1). 4 Multiple integrals: what is the moment of inertia of a disc? Double and triple integrals, polar, cylindrical and spherical coordinates and the Jacobian (math3:N2). 5 Fields and the gradient: which way does heat flow? Scalar and vector fields, the gradient and directional derivatives (math3:N2). 6 Divergence and curl: what is a source, and what is a whirl? The divergence and curl of physical fields, with fluid and magnetic examples (math3:N2). 7 Line and surface integrals: what is the flux of a field through a surface? Work along a path, flux, conservative fields and potentials (math3:N2). 8 Integral theorems: why does a closed surface count the charge inside? The theorems of Gauss and Stokes used on fields (math3:N2). 9 Curvilinear coordinates: how do you write the Laplacian on a sphere? Scale factors and the operators in cylindrical and spherical coordinates (math3:N2). 10 Matrices and linear systems: how do you solve a circuit with five loops? Matrices, determinants and linear systems (math3:A1). 11 Eigenvalues: what are the natural motions of a system? Eigenvalues and eigenvectors, diagonalization and the normal modes of coupled oscillators (math3:A1). 12 First-order differential equations: how fast does coffee cool? Separable and linear equations, with cooling, decay and drag (math3:N4). 13 Second-order linear equations: what does an RLC circuit do? Constant coefficients, the damped and driven oscillator and resonance curves as a method (math3:N4). 14 Fourier series: how can a square wave be made from sines? Fourier coefficients, convergence and the Gibbs phenomenon (math3:N8).

**Experiments.** Home labs: (1) the field of a fridge magnet mapped on a grid with the phone magnetometer (phyphox), with the divergence estimated from the data and the inverse-cube law of a dipole tested; (2) the period of a large-amplitude pendulum against amplitude, compared with the Taylor series of the exact period; (3) the centre of mass of a cardboard shape found by hanging, compared with a double integral; (4) a coffee mug cooling, measured with a kitchen thermometer, fitted with the solution of Newton's law of cooling; (5) an RC circuit charged and discharged, read by an Arduino, with the time constant fitted; (6) a square wave from the phyphox tone generator recorded by a second phone, with the measured harmonic amplitudes compared with the Fourier coefficients 1/n; (7) a three-storey tower of rulers and plasticine shaken by hand, with the mode frequencies from phone video compared with the eigenvalues. Real data: the monthly record of carbon dioxide at Mauna Loa (NOAA Global Monitoring Laboratory), with the seasonal cycle fitted by a short Fourier series; the field model of the Earth from the NOAA World Magnetic Model, compared with the phone magnetometer at the reader's location.

**Simulations.** Short Go programs that check each method numerically. `taylor`: partial sums of Taylor series against the exact function; the error follows the remainder bound. `quad`: numerical integrals against exact ones, including the Gaussian integral √π. `flux`: the numerical flux of a point charge field through a cube and a sphere; it equals the enclosed charge divided by ε₀ for any closed surface. `curl`: the circulation around small loops; it approaches the curl. `modes`: eigenvalues of the tower matrix with Gonum; the trace and determinant agree with the sums and products of the eigenvalues, and the modes agree with lab 7. `cooling`: Euler's method for the cooling law; it converges to the exact exponential at first order. `fourier`: Fourier partial sums of a square wave; the overshoot tends to about 9 percent of the jump (the Gibbs phenomenon).

**Sources.** Boas, *Mathematical Methods in the Physical Sciences* (3rd edition, 2006); Riley, Hobson and Bence, *Mathematical Methods for Physics and Engineering* (3rd edition, 2006); Schey, *Div, Grad, Curl, and All That* (4th edition, 2005).

**Lean.** Mathlib has most of the mathematics of this volume: derivatives and Taylor's theorem, integrals with the fundamental theorem of calculus, the Gaussian integral, the divergence theorem on rectangular boxes, determinants, eigenvalues and the spectral theorem for symmetric matrices, existence and uniqueness for ODEs, and Fourier series with Parseval's identity. Physlib adds gradient and divergence operators on space. Lean boxes: the Gaussian integral, the solution of the cooling equation, and the eigenvectors of a 2 by 2 coupled system. The general Stokes theorem on curved surfaces is not yet in Mathlib, so its use here is a method, with the proof left to math3:N2 and math3:G4.

**Links.** Math 3.0: math3:S23, math3:N1, math3:N2, math3:A1, math3:N4, math3:N8 (each chapter names its volume). Opens: F4, F5, and the mathematics of M1, M2 and E1.

### F4 Mathematical Methods for Physics II

```yaml
code: F4
title: Mathematical Methods for Physics II
slug: mathematical-methods-for-physics-ii
shelf: F
level: undergraduate
year: 2
prereqs: [F3]
math3: [math3:N2, math3:N5]
pages: 500
physh: ["General Physics"]
status: planned
```

**Why read it.** The second year of physics brings partial differential equations: the heat equation, the wave equation, the equations of Laplace and Schrödinger. To solve them you need complex analysis, Fourier and Laplace transforms, special functions, Green's functions and the calculus of variations. This volume teaches these methods through the problems that need them, so that you meet each one in the setting where physicists use it. The proofs are in Math 3.0, named chapter by chapter.

**Milestone.** Boundary-value problems of physics (heat flow in a rod, the potential near a charged sphere, the modes of a drum) solved by separation of variables, Fourier series and special functions, and each solution checked against a measurement; and the Earth's magnetic field reconstructed from its published spherical-harmonic coefficients.

**Chapters.** Part I, Complex methods. 1 Analytic functions: why do two-dimensional potentials come from complex functions? The Cauchy-Riemann equations, conformal maps and flows and fields in the plane (proofs: math3:N5). 2 Contour integration: how do you compute an integral that has no antiderivative? Cauchy's theorem, residues and the integrals of physics, with causality and dispersion relations as an application (math3:N5). Part II, Transforms. 3 The Fourier transform: what is the spectrum of a pulse? Transforms, convolution and the uncertainty relation of signals (math3:N8). 4 The Dirac delta: what is the density of a point charge? Delta functions and distributions as a working tool (math3:N8, math3:N7). 5 The Laplace transform: what does a circuit do when you close the switch? Initial-value problems, transfer functions and the response of linear systems (math3:N4). Part III, Partial differential equations. 6 The equations of physics: why do the same three equations appear everywhere? Laplace, heat and wave equations, their types and their boundary conditions (math3:N9). 7 Separation of variables: how does heat spread in a rod? Separation in Cartesian coordinates with Fourier series (math3:N9). 8 Sturm-Liouville problems: why are the modes always orthogonal? Self-adjoint operators, eigenfunction expansions and completeness as a working fact (math3:N9, math3:N12). 9 Legendre polynomials and spherical harmonics: what is the field near a charged sphere, or of the whole Earth? Separation in spherical coordinates and multipole expansions (math3:N23). 10 Bessel functions: what are the modes of a drum? Separation in cylindrical coordinates, Bessel functions and their zeros (math3:N23). 11 Green's functions: how do you solve an equation for any source? Green's functions for ordinary differential equations and for Poisson's equation, and the method of images (math3:N9). Part IV, Tensors and variations. 12 Cartesian tensors: why is the inertia of a body a matrix? Tensors under rotation, with the inertia, stress and conductivity tensors (math3:A2). 13 The calculus of variations: which path is fastest? The Euler-Lagrange equation with the brachistochrone, Fermat's principle and soap films (math3:N17).

**Experiments.** Home labs: (1) a metal rod heated at one end, with temperatures from four DS18B20 sensors on an Arduino, compared with the series solution of the heat equation; (2) the potential on conductive paper (or a shallow tray of salt water) between two electrodes, mapped with a multimeter and compared with a conformal-map solution; (3) the modes of a drum (a stretched balloon or a frame drum) recorded with the phyphox audio spectrum, with the frequency ratios compared with the zeros of Bessel functions (1.593, 2.136 and so on); (4) the step response of an RLC circuit read by an Arduino, compared with the Laplace-transform solution; (5) a brachistochrone race of two marbles on a straight and a cycloid track cut from card, timed with the phyphox acoustic stopwatch; (6) a hair or thin wire in a laser-pointer beam, with the diffraction pattern read as the Fourier transform of the obstacle (with laser safety rules). Real data: the International Geomagnetic Reference Field (IGRF) published by the International Association of Geomagnetism and Aeronomy, used to reconstruct the field from its spherical-harmonic coefficients; the oblateness coefficient J2 of the Earth from satellite geodesy, as a Legendre-polynomial term.

**Simulations.** `contour`: contour integrals by numerical quadrature; they equal 2πi times the sum of the residues. `fourier`: the discrete Fourier transform of sampled functions; the transform of a Gaussian is a Gaussian with the predicted width. `heatrod`: the heat equation by separation of variables and by finite differences; both agree with each other and with lab 1. `bessel`: Bessel functions by series and recurrence; the zeros agree with the tables of the NIST Digital Library of Mathematical Functions. `igrf`: the geomagnetic field from IGRF coefficients; the field at a location agrees with the NOAA online calculator. `green`: the Green's function of a string under a point load; superposition gives the deflection for any load. `brachistochrone`: minimizes the discretized travel time; the minimizing curve converges to the cycloid.

**Sources.** Boas, *Mathematical Methods in the Physical Sciences* (3rd edition, 2006); Arfken, Weber and Harris, *Mathematical Methods for Physicists* (7th edition, 2013); Riley, Hobson and Bence, *Mathematical Methods for Physics and Engineering* (3rd edition, 2006); Stone and Goldbart, *Mathematics for Physics* (2009).

**Lean.** Mathlib has the Cauchy integral formula on discs, Liouville's theorem, the Fourier transform with inversion and the transform of the Gaussian, the Gamma function, and orthogonal projections in Hilbert spaces. Physlib's mathematics folder adds the physicists' Hermite polynomials, elliptic integrals, tempered distributions and a calculus of variations. Lean boxes: the residue of a simple pole, the Fourier transform of a Gaussian, the orthogonality of sine modes, and the Euler-Lagrange equation for a one-dimensional functional. The general residue theorem and Bessel functions are not yet in Mathlib, so those chapters use the methods with the proofs left to Math 3.0.

**Links.** Math 3.0: math3:N5, math3:N8, math3:N7, math3:N4, math3:N9, math3:N12, math3:N23, math3:A2, math3:N17 (each chapter names its volume). Opens: M3, E4, Q3, F9, F10.

### F5 Computational Physics

```yaml
code: F5
title: Computational Physics
slug: computational-physics
shelf: F
level: undergraduate
year: 2
prereqs: [F3, M1]
math3: [math3:C1]
pages: 400
physh: ["General Physics"]
status: planned
```

**Why read it.** Most problems of physics have no closed-form solution, so physicists compute. In this volume you learn the numerical methods of physics and write each one yourself in Go, a simple, fast language with good tools for testing. The rule of the volume is that no program is trusted until it reproduces a known solution: an exact formula, a conserved quantity or a published number. At the end you can simulate orbits, waves, quantum wells and magnets, and you know how accurate the results are.

**Milestone.** The critical temperature of the two-dimensional Ising model from a Metropolis Monte Carlo program in Go, with finite-size scaling and an error analysis, compared with Onsager's exact value T_c = 2/ln(1 + √2) (in units where J = k_B = 1).

**Chapters.** 1 Go for physicists: how do you write a program that you can trust? The language, packages, plots, tests with `go test`, and version control. 2 Numbers in a computer: why is 0.1 + 0.2 not 0.3? Floating-point numbers, rounding, cancellation and the condition of a problem. 3 Roots and minima: where does a cable hang lowest? Bisection, Newton's method, the secant method and golden-section search, with their convergence rates. 4 Derivatives and interpolation: how do you differentiate measured data? Finite differences, the trade-off between truncation and rounding errors, Richardson extrapolation and splines. 5 Integration: how do you integrate a function that has no antiderivative? Trapezoid, Simpson, Gaussian quadrature and adaptive methods, with the order of each checked. 6 Ordinary differential equations: how do you follow a projectile with drag? Euler, Runge-Kutta and adaptive step control. 7 Hamiltonian integrators: why does a simulated planet spiral away? The velocity Verlet and leapfrog methods and the conservation of energy over long times. 8 Linear algebra: how do you solve a network of resistors or find the modes of a molecule? Gaussian elimination, LU decomposition and eigenvalue routines, written once and then used from Gonum. 9 Boundary-value and eigenvalue problems: what are the energy levels of a quantum well? The shooting method and the finite-difference matrix method for the Schrödinger equation. 10 The fast Fourier transform: what are the frequencies in a signal? The FFT, sampling, aliasing and windowing. 11 Partial differential equations: how does heat spread in a plate? Explicit and Crank-Nicolson schemes for diffusion, the wave equation, relaxation methods for Poisson's equation, and von Neumann stability. 12 Random numbers and Monte Carlo integration: how can randomness compute π? Pseudo-random generators, sampling and the 1/√N error. 13 The Metropolis algorithm: how do you simulate a magnet? Markov chains, detailed balance, the Ising model and finite-size scaling. 14 Molecular dynamics: how does a gas of atoms reach equilibrium? Lennard-Jones particles, periodic boundaries, temperature and the radial distribution function.

**Experiments.** Computational experiments with real data: (1) the orbit of a comet integrated from published elements and compared with JPL Horizons positions; (2) a phone accelerometer record differentiated and integrated, with the noise amplification measured; (3) the audio of a phone recording analysed by the reader's own FFT and compared with the phyphox spectrum; (4) the heat equation solved for the rod of F4, lab 1, and compared with the measured temperatures; (5) the energy levels of a finite square well compared with the exact transcendental equation, and of a harmonic well compared with (n + 1/2)ħω; (6) molecular dynamics of argon compared with published measurements of the radial distribution function of liquid argon from neutron scattering (Yarnell and colleagues, Physical Review A 1973). The programs run on the reader's laptop; no cluster is needed.

**Simulations.** Each chapter has its programs, and each states its check. `roots`: Newton's method converges quadratically, measured by the digits gained per step. `quad`: Simpson's rule error falls as h⁴ and Gaussian quadrature is exact for polynomials of degree 2n minus 1. `rk4`: the error of Runge-Kutta falls as h⁴ on the harmonic oscillator, checked against the exact solution. `verlet`: the energy error of velocity Verlet stays bounded for a million Kepler orbits while that of RK4 drifts. `eigen`: the finite-difference eigenvalues of the infinite well converge to n²π²/2 at second order. `fft`: the FFT agrees with the direct DFT and runs in N log N time, measured. `heat`: the explicit scheme becomes unstable above the predicted limit Δt = Δx²/2D. `poisson`: the potential of a capacitor by successive over-relaxation, compared with the analytic solution. `pi`: Monte Carlo estimate of π with error falling as 1/√N. `ising`: Metropolis simulation of the 2D Ising model; the Binder cumulant crossing gives T_c within its error of Onsager's value, and the energy at low temperature matches the exact series. `md`: Lennard-Jones molecular dynamics; total energy is conserved and the radial distribution function matches the argon data.

**Sources.** Newman, *Computational Physics* (2013); Landau, Páez and Bordeianu, *Computational Physics: Problem Solving with Python* (3rd edition, 2015), whose programs the reader rewrites in Go; Press, Teukolsky, Vetterling and Flannery, *Numerical Recipes* (3rd edition, 2007); Donovan and Kernighan, *The Go Programming Language* (2015).

**Lean.** Lean's floating-point numbers have no proved properties, so the programs themselves are not verified. Mathlib supports the analysis behind them: Taylor's theorem gives the local error of Euler's method and of a finite difference, and a Lean box proves that the leapfrog map of a harmonic oscillator has determinant 1 (it preserves phase-space area). Detailed balance of the Metropolis rule on a finite state space is a short Lean box with Mathlib's finite sums. Convergence proofs for Runge-Kutta methods and Monte Carlo error bounds in Lean are long-term targets.

**Links.** Math 3.0: math3:C1 (numerical analysis), math3:C3 (numerical linear algebra), math3:C10 (numerical PDE), math3:C13 (Monte Carlo methods). Opens: F6, and the Go programs of every shelf.

### F6 Data Analysis for Physicists

```yaml
code: F6
title: Data Analysis for Physicists
slug: data-analysis-for-physicists
shelf: F
level: undergraduate
year: 2
prereqs: [F2, F5]
math3: [math3:P2]
pages: 360
physh: ["General Physics"]
status: planned
```

**Why read it.** Modern physics is often a statistical argument: a peak in a mass spectrum, a chirp in a detector, a tension between two values of the Hubble constant. In this volume you learn the methods behind such claims, from likelihood to Bayesian inference and Markov chain Monte Carlo, and you use them on real data from particle physics, gravitational waves and cosmology. You write the analysis code in Go and test it on simulated data first. At the end you can judge a claim of discovery and make one.

**Milestone.** The Higgs boson found in the four-lepton channel of the CMS open data: a likelihood fit of signal and background, the mass with its uncertainty, and the local and global significance, compared with the published values.

**Chapters.** 1 Probability for data: what is the chance of a count? Distributions for physics data, from Poisson counts to Gaussian noise, and the meaning of probability. 2 Likelihood: which parameter makes the data most probable? The likelihood function, maximum likelihood, and its properties for large samples. 3 Fitting nonlinear models: how do you fit a resonance curve? Nonlinear least squares, the covariance from the curvature, and the trap of local minima. 4 Bayesian inference: what do you believe after the measurement? Priors, posteriors, marginalization and credible intervals, with the choice of priors. 5 Markov chain Monte Carlo: how do you explore a posterior in twenty dimensions? Metropolis-Hastings, ensemble samplers and Hamiltonian Monte Carlo, with convergence checks. 6 Monte Carlo errors: how accurate is a simulation result? Autocorrelation times, binning, the bootstrap and the jackknife. 7 Hypothesis tests: what does five sigma mean? Test statistics, p-values, the 5σ convention and its reasons. 8 Nuisance parameters and systematics: how do you include an uncertain calibration? Profile likelihoods, marginalization and upper limits with the CLs method. 9 The look-elsewhere effect: why is a 3σ bump often a fluke? Trials factors, global significance and the Gross-Vitells method. 10 Model comparison: is a new parameter needed? Likelihood ratios, Bayes factors and information criteria. 11 Signals in time: is there a periodic signal in uneven data? The Lomb-Scargle periodogram and the matched filter. 12 Unfolding and deconvolution: what was the true spectrum before the detector smeared it? Response matrices, regularization and their dangers. 13 Combining results and tensions: do two experiments disagree? Combinations with correlations, and the cases of the Hubble constant and the muon magnetic moment. 14 Blind analysis and good practice: how do you avoid fooling yourself? Blinding, pre-registration, reproducible pipelines and the record of false discoveries.

**Experiments.** All with real, open data. (1) The four-lepton mass spectrum from the CMS open data of 2011 and 2012 (CERN Open Data portal, Higgs to four leptons analysis example), fitted for the milestone. (2) The strain data of GW150914 from the Gravitational Wave Open Science Center, analysed with a matched filter. (3) The Pantheon+ supernova distances (Scolnic and colleagues, 2022) with their full covariance matrix, fitted for H0 and the matter density by MCMC. (4) The tension between H0 from the cosmic microwave background (Planck 2018: 67.4 ± 0.5 km/s/Mpc) and from Cepheids and supernovae (SH0ES 2022: 73.04 ± 1.04 km/s/Mpc), computed as a significance and discussed. (5) The muon anomalous magnetic moment: the final Fermilab result of June 2025, the theory values of 2020 and 2025, and how the tension changed. (6) A TESS or Kepler light curve from the MAST archive, with a planet's period found by Lomb-Scargle and box search, compared with the NASA Exoplanet Archive. (7) The reader's own phyphox data, with a resonance curve fitted by nonlinear least squares. (8) Published tables from HEPData, refitted.

**Simulations.** `mlfit`: maximum likelihood and nonlinear least squares with Gonum's optimizer; the checks are the certified results of the NIST Statistical Reference Datasets for nonlinear regression. `mcmc`: Metropolis-Hastings and Hamiltonian Monte Carlo; on a correlated Gaussian target they recover the known mean and covariance, and the integrated autocorrelation time agrees with the analytic value for an AR(1) process. `bootstrap`: the bootstrap and jackknife errors of a mean agree with σ/√N, and for a ratio they agree with the propagated error. `higgs4l`: reads the open data, fits signal plus background, and computes the significance with toy experiments; the fitted mass agrees with the published value within the uncertainty. `lee`: toy experiments for the look-elsewhere effect; the trials factor agrees with the Gross-Vitells formula. `lomb`: the Lomb-Scargle periodogram; it recovers an injected period and the period of a known exoplanet. `matched`: a matched filter on GWOSC strain; the signal-to-noise ratio agrees with the GWOSC tutorial values. `unfold`: unfolding by matrix inversion and by regularized methods; inversion amplifies noise, as predicted by the condition number.

**Sources.** Sivia and Skilling, *Data Analysis: A Bayesian Tutorial* (2nd edition, 2006); Cowan, *Statistical Data Analysis* (1998); Behnke, Kröninger, Schott and Schörner-Sadenius (editors), *Data Analysis in High Energy Physics* (2013); Gregory, *Bayesian Logical Data Analysis for the Physical Sciences* (2005).

**Lean.** Mathlib has probability measures, conditional probability with Bayes' theorem, expectation, variance, independence, Gaussian distributions on the reals and the strong law of large numbers. Lean boxes: Bayes' theorem in the form used for posteriors, the variance of a sum of independent variables, and detailed balance of the Metropolis-Hastings kernel on a finite state space. The convergence of MCMC on continuous spaces and the asymptotic distribution of the likelihood ratio (Wilks's theorem) are beyond present support.

**Links.** Math 3.0: math3:P2 (statistics), math3:P7 (mathematical statistics), math3:C13 (Monte Carlo methods), math3:C5 (data analysis), math3:C6 (signal processing). Opens: F8, F11, F15, H6, A4, A11, A12.

### F7 History of Physics to 1945

```yaml
code: F7
title: History of Physics to 1945
slug: history-of-physics-to-1945
shelf: F
level: undergraduate
year: 2
prereqs: [S22]
math3: []
pages: 400
physh: ["General Physics"]
status: planned
```

**Why read it.** Textbooks give the results of physics in a clean order, but the people who found them worked with unclear ideas, poor instruments and wrong guesses. In this volume you read what they wrote, in translation where needed, and you reproduce their key results from their own numbers. You see how evidence changed minds, and why some correct ideas took decades to be accepted. You also learn the methods of the historian: how to read a source, and how to avoid reading the past with the eyes of the present.

**Milestone.** Ten results reproduced from their primary sources, from Galileo's observations of the moons of Jupiter to Chadwick's neutron, each with the original data, a modern analysis and a short essay on what the authors could and could not know.

**Chapters.** 1 Reading the past: how does a historian work? Primary and secondary sources, archives, translation and the danger of writing history backwards from the present. 2 The new astronomy: how did Galileo and Kepler change the heavens? Kepler's *Astronomia nova* (1609) and Galileo's *Sidereus nuncius* (1610), with Galileo's observations of Jupiter's moons. 3 Motion and the *Principia*: how did Newton unite heaven and earth? Galileo's *Two New Sciences* (1638), Newton's *Principia* (1687) and the reception of action at a distance. 4 Instruments and the experimental life: how did the Royal Society decide what was a fact? Boyle's air pump, the telescope and the culture of witnessing. 5 Heat and energy: how did heat become a form of energy? Carnot (1824), Joule's paddle-wheel experiments, and Clausius and Kelvin on the second law. 6 Electricity and magnetism: how did the field become real? Ørsted (1820), Faraday's notebooks and lines of force, and Maxwell's equations (1865). 7 Light and waves: was light a wave or a particle? Young, Fresnel, the speed of light (Fizeau, Foucault) and Hertz's radio waves (1887 to 1888). 8 Atoms and statistics: were atoms real? Boltzmann, the kinetic theory, the debate with the energeticists, and Perrin's measurements of Brownian motion (1908 to 1909). 9 The crisis of 1895 to 1905: what were X-rays, radioactivity and the electron? Röntgen, Becquerel, the Curies and J. J. Thomson. 10 Relativity: why did Einstein change space and time? The ether, the Michelson-Morley experiment, Lorentz and Poincaré, and Einstein's 1905 papers. 11 The quantum: how did energy become discrete? Planck (1900), Einstein's light quanta (1905), Bohr's atom (1913) and Moseley's X-ray spectra. 12 Quantum mechanics: how was a new mechanics made in two years? Heisenberg (1925), Schrödinger (1926), the Solvay conference of 1927 and the debate between Bohr and Einstein. 13 The nucleus: what is inside the atom? Rutherford's nucleus, Chadwick's neutron (1932), and the discovery of fission by Hahn, Strassmann, Meitner and Frisch (1938 to 1939). 14 Physics and war: what did physics become after 1939? The Manhattan Project, the bomb, and the moral questions of physicists, as the bridge to F14.

**Experiments.** Reproductions from primary sources, with home labs where possible. (1) Jupiter's moons observed with binoculars on a tripod over several nights, compared with Galileo's drawings in *Sidereus nuncius*, and Kepler's third law fitted to the four moons. (2) Kepler's analysis of the orbit of Mars repeated with Tycho Brahe's oppositions as published in *Astronomia nova*. (3) Ørsted's experiment with a battery, a wire and a compass, and the phone magnetometer. (4) Joule's 1850 paddle-wheel data (Philosophical Transactions) reanalysed for the mechanical equivalent of heat with modern uncertainty methods (F2). (5) Brownian motion of fat drops in diluted milk seen through a clip-on phone microscope, tracked in Tracker, with Avogadro's number estimated as Perrin did, and Perrin's published data reanalysed. (6) Balmer's 1885 formula fitted to the wavelengths of hydrogen published by Ångström, and checked with a home spectrometer made from a DVD (as in E3). (7) Millikan's 1913 oil-drop data (Physical Review) reanalysed, with the question of the drops he did not use. (8) Moseley's 1913 X-ray frequencies fitted to show that the atomic number is the nuclear charge. (9) Chadwick's 1932 recoil data reanalysed for the mass of the neutron. (10) Hubble's 1929 velocity-distance table refitted, with the distance scale error that later work corrected. Primary sources online: the Newton Project (University of Oxford), the Galileo collections of the Museo Galileo in Florence, the digital edition of *The Collected Papers of Albert Einstein* (Princeton University Press), the Royal Society's archive of the Philosophical Transactions, Gallica (Bibliothèque nationale de France) for French sources, and the Nobel lectures at nobelprize.org.

**Simulations.** `kepler-mars`: fits an ellipse to Tycho's Mars oppositions as Kepler did, and compares it with the modern orbit from JPL Horizons. `jupiter-moons`: Kepler's third law for the Galilean moons from the reader's observations; the slope gives the mass of Jupiter within the uncertainty of the data. `joule`: weighted mean and uncertainty of Joule's measurements, compared with the modern value of the calorie. `perrin`: mean square displacement of tracked particles; the slope gives the diffusion coefficient and Avogadro's number. `millikan`: the charges of all drops, with the greatest common divisor found by a likelihood fit; the result is compared with the exact value of e from the 2019 SI. `moseley`: a straight-line fit of √f against Z. `hubble1929`: the fit and its uncertainty, with the modern distances to the same galaxies.

**Sources.** Segrè, *From Falling Bodies to Radio Waves* (1984); Segrè, *From X-Rays to Quarks* (1980); Pais, *Subtle Is the Lord: The Science and the Life of Albert Einstein* (1982); Buchwald and Fox (editors), *The Oxford Handbook of the History of Physics* (2013).

**Lean.** Little support, because history is not a deductive subject. The derivations that each period reached (Kepler's laws from Newton's, the Planck law, the Bohr energy levels) have their Lean boxes in their home volumes (M1, T2, Q1), and this volume links to them. The units library of Physlib checks the conversions from historic units to SI.

**Links.** Math 3.0: none needed beyond school mathematics. Opens: F13, F14.

### F8 Experimental Methods and Instrumentation

```yaml
code: F8
title: Experimental Methods and Instrumentation
slug: experimental-methods-and-instrumentation
shelf: F
level: undergraduate
year: 3
prereqs: [F6, E2]
math3: []
pages: 420
physh: ["General Physics"]
status: planned
```

**Why read it.** Most new physics comes from better measurements. In this volume you learn how real experiments are designed and built: how sensors turn physics into signals, how to control temperature, pressure and position, how particle detectors work, and how a measurement is made traceable to the SI. You build each instrument from cheap parts, with an Arduino or an ESP32 and Go programs that read and control it, and you learn how the same ideas scale up in research laboratories.

**Milestone.** A home Kibble (watt) balance built from LEGO-style parts, magnets and a coil, after the design of Chao and colleagues (American Journal of Physics 2015), that measures a mass of a few grams in terms of h through voltage and current measurements, with a full uncertainty budget and its traceability chain to the SI stated.

**Chapters.** 1 Designing an experiment: what limits a measurement? Signal, noise, systematic error and the choice of method, with null and differential measurements. 2 Sensors and transducers: how do you turn temperature, force or light into a voltage? Thermistors, strain gauges, photodiodes, Hall sensors and MEMS accelerometers. 3 Signal conditioning: how do you read a small signal? Bridges, instrumentation amplifiers and filters, building on E2. 4 Digitization and data acquisition: what does an ADC do to a signal? Resolution, sampling, timing and the design of a data acquisition program in Go. 5 Noise in practice: how do you find and remove noise in a real setup? Grounding, shielding, interference and averaging, with the noise theory of E2 recalled. 6 Feedback and control: how do you hold a temperature to a millikelvin? Feedback loops, PID control, tuning and stability. 7 Optics on the bench: how do you measure a nanometre with a laser pointer? Alignment, the Michelson interferometer as an instrument, and optical detectors. 8 Vacuum and low temperature: how do you make an empty and cold space? Pumps, gauges, leaks, cryostats and thermometry at low temperature. 9 Radiation detectors: how do you see a single particle? Gas counters, scintillators with silicon photomultipliers, semiconductor detectors and the cloud chamber. 10 Time and frequency: how do you measure time to a nanosecond? Oscillators, counters, GPS-disciplined clocks and the Allan deviation. 11 Calibration and traceability: how does your scale know what a kilogram is? Calibration chains, reference standards and the SI since 2019. 12 Electrical metrology: how are the volt, the ohm and the kilogram tied to h and e? The Josephson and quantum Hall effects as standards, and the Kibble balance. 13 Automation, safety and records: how do you run an experiment for a month? Automated control in Go, logging, safety rules for lasers, high voltage and radiation, and the lab notebook.

**Experiments.** Home and bench labs with cheap parts: (1) a thermistor calibrated against ice water and boiling water, then used in a PID-controlled heated block on an ESP32, with the loop tuned and the stability measured; (2) a strain-gauge kitchen scale rebuilt with an HX711 amplifier and calibrated with known masses; (3) a Michelson interferometer on a heavy board with a laser pointer and a beam splitter, used to measure the thermal expansion of a metal rod; (4) a diffusion cloud chamber with isopropyl alcohol and dry ice, showing tracks of cosmic-ray muons and alpha particles; (5) a Geiger counter kit and a scintillator with a silicon photomultiplier, used to measure the cosmic-ray muon rate against the zenith angle; (6) the Allan deviation of a microcontroller's crystal oscillator against the pulse-per-second output of a GPS module; (7) a simple vacuum chamber with a hand pump and a pressure sensor, used to show the speed of sound against pressure; (8) the Kibble balance of the milestone. Real data: published Allan deviations of atomic clocks; the published cosmic-ray muon flux at sea level from the Particle Data Group review; the Josephson and quantum Hall constants in CODATA 2022.

**Simulations.** `daq`: a Go data-acquisition program for the microcontroller over USB serial; the check is a known test signal recovered with the right amplitude and timing. `pid`: simulation of a thermal plant with a PID controller; the tuning from the Ziegler-Nichols rule gives the predicted overshoot, and the simulated response matches the measured one. `allan`: Allan deviation of a time series; white frequency noise gives the slope minus one half, and the GPS data reproduce the expected crossover. `fringes`: fringe counting from a photodiode signal; the expansion coefficient of aluminium agrees with the handbook value. `muon`: the angular distribution of cosmic-ray muons; the data follow cos²θ as published. `kibble`: the uncertainty budget of the balance, propagated by Monte Carlo; the measured mass agrees with a calibrated weight within the budget.

**Sources.** Horowitz and Hill, *The Art of Electronics* (3rd edition, 2015); Moore, Davis and Coplan, *Building Scientific Apparatus* (4th edition, 2009); Knoll, *Radiation Detection and Measurement* (4th edition, 2010).

**Lean.** Little support for the craft of experiment. Lean boxes check the mathematics of the methods: the transfer function of a PID loop and the stability condition of a first-order plant, the Allan variance of white frequency noise, and the Kibble balance equation m g v = U I with the units library of Physlib, which shows that the mass follows from h through the Josephson and quantum Hall relations.

**Links.** Math 3.0: math3:C6 (signal processing), math3:C24 (control theory), math3:P2 (statistics). Opens: experimental work on every shelf; proposed as a prerequisite of H6 and A4 (Proposed changes).

## Graduate

### F9 Symmetry and Geometry for Physicists

```yaml
code: F9
title: Symmetry and Geometry for Physicists
slug: symmetry-and-geometry-for-physicists
shelf: F
level: graduate
prereqs: [F4]
math3: [math3:A3, math3:G4]
pages: 500
physh: ["General Physics", "Particles & Fields", "Condensed Matter, Materials & Applied Physics"]
status: planned
state: 2026-12
```

**Why read it.** Symmetry decides which transitions are allowed, how electrons fill bands, why particles come in families and how forces arise from gauge fields. Geometry and topology explain why some properties of matter are exact even in a dirty sample. This volume gives you the group theory, differential geometry and topology that graduate physics uses, each taught through the physics that needs it, with the proofs in Math 3.0.

**Milestone.** Representation theory used to predict the infrared and Raman lines of a molecule and the degeneracies of a crystal band; and the Chern number of a two-dimensional band computed as the integral of a curvature, which explains the quantized Hall conductance.

**Chapters.** Part I, Groups and representations. 1 Symmetry groups: what is a symmetry of a physical system? Groups, subgroups, classes and the symmetry groups of molecules and crystals (proofs: math3:A3). 2 Representations and characters: how does symmetry split energy levels? Irreducible representations, characters, the great orthogonality theorem and projection operators (math3:A8). 3 Molecular vibrations and selection rules: which lines appear in an infrared spectrum? Normal modes classified by symmetry, and selection rules from matrix elements (math3:A8). 4 Crystals: why are there 230 space groups? Point groups, space groups, Bloch's theorem as a statement about the translation group, and degeneracies in bands (math3:A8). Part II, Continuous groups. 5 Rotations: what is the difference between SO(3) and SU(2)? Lie groups, Lie algebras, the double cover and spinors (math3:G12, math3:A9). 6 Tensor operators: why does angular momentum add as it does? Clebsch-Gordan series and the Wigner-Eckart theorem as statements about representations (math3:A9); the quantum use is in Q3. 7 SU(3) and the quark model: why did Gell-Mann predict the Ω⁻? Weights, roots, the eightfold way and the Gell-Mann-Okubo mass formula (math3:A9). 8 The Lorentz and Poincaré groups: what is a particle? Representations of the Lorentz group and Wigner's classification by mass and spin (math3:G12). Part III, Geometry and topology. 9 Manifolds and differential forms: what is the natural language of fields? Tangent spaces, forms, the exterior derivative, and Maxwell's equations and thermodynamics in forms (math3:G4). 10 Fibre bundles and connections: what is a gauge field? Principal bundles, connections and curvature, with the Dirac monopole and the Aharonov-Bohm effect (math3:G21). 11 Holonomy: why does a Foucault pendulum not return to its plane? Parallel transport and holonomy, with the falling cat and the pendulum; the quantum geometric phase is homed in Q3 (math3:G8). 12 Homotopy and defects: why can a vortex not unwind? Homotopy groups and the classification of defects in superfluids, liquid crystals and magnets (math3:G5). 13 Characteristic classes: why is the Hall conductance an integer? Chern classes and Chern numbers of bands (math3:G11). 14 Symmetry and topology together: how many kinds of topological insulators are there? The tenfold classification, symmetry indicators and topological quantum chemistry (math3:G11).

**Experiments.** Experiments of the field, with open data: infrared and Raman spectra of carbon dioxide and methane from the NIST Chemistry WebBook, assigned by symmetry; crystal structures from the Crystallography Open Database and symmetry data from the Bilbao Crystallographic Server; baryon masses from the Particle Data Group, used to test the Gell-Mann-Okubo formula, and the 1964 discovery of the Ω⁻ at Brookhaven (Barnes and colleagues, Physical Review Letters 1964); the quantized Hall resistance (von Klitzing, Dorda and Pepper, Physical Review Letters 1980); the Aharonov-Bohm effect with electron holography (Tonomura and colleagues, Physical Review Letters 1986); topological defects in liquid crystals seen with crossed polarizers; the holonomy of the Foucault pendulum, from published measurements of its precession at several latitudes.

**Simulations.** `chartable`: builds character tables from the multiplication table of a finite group; the rows are orthogonal and agree with published tables. `vibsym`: decomposes the vibrations of a molecule into irreducible representations; the number of infrared and Raman lines agrees with the NIST spectra. `su3`: weight diagrams and the Gell-Mann-Okubo fit to PDG masses; the formula holds to about 1 percent. `wigner`: Wigner D-matrices; they are unitary and multiply as the group does. `holonomy`: parallel transport around a loop on a sphere; the rotation angle equals the enclosed solid angle, and the Foucault rate follows. `chern`: the lattice Chern number of the Haldane model by the method of Fukui, Hatsugai and Suzuki (2005); it is an exact integer and its phase diagram agrees with Haldane (1988). `defects`: the XY model on a lattice; vortices carry integer winding numbers and annihilate in pairs.

**Recent research.** Topological quantum chemistry (Bradlyn and colleagues, Nature 2017) and symmetry indicators (Po, Vishwanath and Watanabe, Nature Communications 2017) turned the representation theory of space groups into a search method for topological materials, with catalogues of thousands of candidates. Generalized global symmetries (Gaiotto, Kapustin, Seiberg and Willett, Journal of High Energy Physics 2015), including higher-form symmetries, and later non-invertible symmetries, gave new tools for phases of matter and field theory. Altermagnetism, a magnetic phase classified by spin groups (Šmejkal, Sinova and Jungwirth, Physical Review X 2022), was confirmed by photoemission in MnTe (Krempaský and colleagues, Nature 2024). Open problems: a full classification of interacting topological phases, and the physical meaning of non-invertible symmetries in experiments.

**Sources.** Zee, *Group Theory in a Nutshell for Physicists* (2016); Dresselhaus, Dresselhaus and Jorio, *Group Theory: Application to the Physics of Condensed Matter* (2008); Nakahara, *Geometry, Topology and Physics* (2nd edition, 2003); Frankel, *The Geometry of Physics* (3rd edition, 2011).

**Lean.** Mathlib has a good base: groups and their actions, representations of finite groups with Maschke's theorem and the orthogonality of characters, Lie algebras with root systems and the Killing form, Lie groups as manifolds, vector bundles and the fundamental group. Physlib adds the groups of physics: SO(3), the special unitary Lie algebras with the Gell-Mann matrices, and the Lorentz group with SL(2, C). Lean boxes: the character table of a small point group, the orthogonality check, the commutation relations of su(2) and su(3), and the double cover of SO(3) by SU(2). Differential forms on manifolds are only partly in Mathlib, and de Rham cohomology, Chern classes and the higher homotopy groups of spheres are not yet available, so Part III uses the methods with proofs in Math 3.0.

**Links.** Math 3.0: math3:A3, math3:A8, math3:A9, math3:G12, math3:G4, math3:G21, math3:G8, math3:G5, math3:G11 (each chapter names its volume). Opens: R3, H3; recalled by Q3, C2, C8 and H2.

### F10 Asymptotics, Perturbation and Green's Functions

```yaml
code: F10
title: Asymptotics, Perturbation and Green's Functions
slug: asymptotics-perturbation-and-greens-functions
shelf: F
level: graduate
prereqs: [F4]
math3: [math3:N23]
pages: 420
physh: ["General Physics"]
status: planned
state: 2026-12
```

**Why read it.** Exact solutions are rare, and most results of theoretical physics are approximations: a series in a small parameter, an integral evaluated near its peak, a solution matched across a thin layer. This volume teaches the methods that make approximations reliable, and it shows what to do when a series diverges, as the series of physics usually do. Green's functions give the language to state the answers. Each method is taught through a physics problem, with the proofs in Math 3.0.

**Milestone.** The divergent perturbation series of the anharmonic oscillator (whose coefficients Bender and Wu found in 1969) summed by the Borel method and checked against the exact energy from numerical diagonalization, with the large-order behaviour explained by the instanton (resurgence).

**Chapters.** 1 Asymptotic series: why can a divergent series give a good answer? Asymptotic expansions, optimal truncation and Stirling's formula (proofs: math3:N23). 2 Laplace's method: why is a partition function dominated by one state? Integrals with a large parameter, with statistical mechanics examples (math3:N23). 3 Stationary phase: why does a ship's wake have an angle of 19.5 degrees? Oscillatory integrals, Kelvin's ship wake and the classical limit of waves (math3:N23). 4 Steepest descent: why are rainbows bright at one angle? Saddle points in the complex plane, the Airy function and caustics (math3:N23, math3:N5). 5 The WKB method: how do you solve a wave equation with a slowly varying medium? WKB as a general method, turning points and connection formulas, with tunnelling and wave guides (math3:N23, math3:N25); the use in quantum mechanics is homed in Q2. 6 Singular perturbations: what happens when the small parameter multiplies the highest derivative? Boundary layers and matched asymptotic expansions (math3:N23). 7 Multiple scales and averaging: why does a pendulum on a vibrating support stand upside down? Secular terms, the method of multiple scales and the Kapitza pendulum (math3:N10). 8 Green's functions in time: how does a system respond to a kick? Retarded and advanced Green's functions, causality and the spectral representation (math3:N9, math3:N12). 9 Integral equations and the Born series: how do you solve a scattering problem? Lippmann-Schwinger equations and the convergence of the Born series (math3:N24). 10 Dispersion relations as a method: how does causality constrain a response? Analyticity in the upper half plane and sum rules; the Kramers-Kronig relations are homed in E5 (math3:N5). 11 Divergent series in physics: why does perturbation theory diverge? Dyson's argument for QED and large-order behaviour (math3:N23). 12 Borel summation and resurgence: can a divergent series be summed? Borel transforms, Padé approximants, transseries and instantons (math3:N23, math3:N38). 13 The renormalization group as an asymptotic method: why do some expansions need resumming? The RG for differential equations (Chen, Goldenfeld and Oono, 1996) as a bridge to T4. 14 Exact asymptotics: what is universal in a random growth? Painlevé equations and the Tracy-Widom distribution as asymptotic laws, with the physics of growth in T8 (math3:N38).

**Experiments.** Experiments of the field: supernumerary rainbows from a single drop or a glass sphere lit by a laser pointer, explained by the Airy theory (with laser safety rules); the ship-wake angle measured in Sentinel-2 satellite images (Copernicus), and the smaller angles at high Froude number found by Rabaud and Moisy (Physical Review Letters 2013); the Geiger-Nuttall law of alpha decay, tested with half-lives and decay energies from the NuDat database of the National Nuclear Data Center, against the WKB tunnelling rate; the Kapitza pendulum on a jigsaw or a vibrating speaker, filmed by phone; the Tracy-Widom distribution in the growth of turbulent liquid-crystal interfaces (Takeuchi and Sano, Physical Review Letters 2010).

**Simulations.** `stirling`: the error of Stirling's formula with big floats; it follows the next term 1/(12n). `laplace`: a partition function by Laplace's method against exact evaluation. `wake`: the stationary-phase wake pattern; the angle is arcsin(1/3) ≈ 19.47 degrees. `airy`: the Airy function by its series and by steepest descent; the asymptotic form is accurate beyond a few units of the argument. `wkb`: transmission through a smooth barrier by WKB and by direct numerical integration; they agree as the barrier gets wide. `matched`: the boundary-layer problem εy'' + y' + y = 0; the composite expansion converges to the numerical solution as ε goes to zero. `kapitza`: the inverted pendulum stable above the predicted drive amplitude. `borel`: Padé-Borel summation of the anharmonic-oscillator series; the result agrees with the energy from diagonalization to many digits. `born`: the Born series for a Yukawa potential against the exact partial-wave result.

**Recent research.** Resurgence has become a method of physics: Dunne and Ünsal (Journal of High Energy Physics 2012) linked divergent perturbation series and instantons in quantum field theory, and the review by Aniceto, Başar and Schiappa (Physics Reports 2019) gives the transseries method. Heller and Spaliński (Physical Review Letters 2015) showed that the gradient expansion of relativistic hydrodynamics diverges and found a hydrodynamic attractor. Scattering-amplitude methods with asymptotic expansions gave the third post-Minkowskian order of the two-body problem in gravity (Bern and colleagues, Physical Review Letters 2019), used for gravitational-wave templates. Open problems: the resurgent structure of realistic quantum field theories, and rigorous control of asymptotic series in many-body physics.

**Sources.** Bender and Orszag, *Advanced Mathematical Methods for Scientists and Engineers* (1978); Hinch, *Perturbation Methods* (1991); Olver, *Asymptotics and Special Functions* (1974); Economou, *Green's Functions in Quantum Physics* (3rd edition, 2006).

**Lean.** Mathlib has the language of asymptotics (big-O, little-o and asymptotic equivalence), Stirling's formula, the Gamma function and the Gaussian integral. Lean boxes: Stirling's formula as an asymptotic equivalence, the first terms of an asymptotic expansion of a Laplace integral with a quadratic exponent, and the Green's function of a damped oscillator as the solution with a delta source. Laplace's method in general, stationary phase, WKB, matched asymptotics and Borel summation are not yet in Mathlib; they are formalization targets.

**Links.** Math 3.0: math3:N23, math3:N5, math3:N25, math3:N10, math3:N9, math3:N12, math3:N24, math3:N38 (each chapter names its volume). Recalled by Q3, T4, H2 and E5; proposed as a prerequisite of C3 (Proposed changes).

### F11 Large-Scale Scientific Computing

```yaml
code: F11
title: Large-Scale Scientific Computing
slug: large-scale-scientific-computing
shelf: F
level: graduate
prereqs: [F6]
math3: [math3:C3, math3:C10]
pages: 450
physh: ["Interdisciplinary Physics", "General Physics"]
status: planned
state: 2026-12
```

**Why read it.** Research codes in physics solve systems with millions or billions of unknowns: a turbulent flow, a galaxy, a lattice of quarks, a climate. At that scale the algorithm matters more than the hardware, and a code that is not verified is worse than no code. This volume teaches the algorithms of large-scale computing and how to run them in parallel, in Go first, and then on clusters and accelerators. Each solver is verified against an exact or a published solution before it is used.

**Milestone.** A parallel solver for a three-dimensional partial differential equation, written in Go and verified by the method of manufactured solutions at its design order, that scales to all cores of a multi-core server with measured strong and weak scaling, and that reproduces a published benchmark (the decay of the Taylor-Green vortex).

**Chapters.** 1 Performance: why does a program run at 5 percent of peak speed? The memory hierarchy, the roofline model and profiling Go programs. 2 Parallel programming in Go: how do you use all cores of a machine? Goroutines, channels, data races and domain decomposition. 3 Distributed computing: how do you use many machines? Message passing between processes, halo exchange, and the use of MPI from Go through cgo where it is needed. 4 Sparse linear systems: how do you solve a system with a billion unknowns? Sparse storage, the conjugate gradient method, GMRES and preconditioners. 5 Multigrid: can a solver run in time proportional to the number of unknowns? Smoothing, coarse grids, V-cycles and full multigrid. 6 Spectral methods: when does a solution converge exponentially? Fourier and Chebyshev methods, dealiasing and parallel FFTs. 7 Finite volumes and shocks: how do you compute a flow with a discontinuity? Conservation form, Riemann solvers, Godunov methods and limiters. 8 Finite elements: how do you solve a problem on a complicated shape? Weak forms, meshes, assembly and error estimates. 9 N-body methods: how do you compute the gravity of a billion stars? Tree codes (Barnes-Hut), the fast multipole method and particle-mesh Ewald. 10 Particle-in-cell: how do you simulate a plasma? Charge deposition, field solve, particle push and noise; the physics is in E8. 11 Parallel random numbers and Monte Carlo: how do a thousand processes avoid using the same random numbers? Counter-based generators and statistical tests. 12 Accelerators: what can a GPU do for physics? The GPU model, the honest limits of Go (no native GPU support; calls to CUDA or other libraries through cgo), and when to write kernels in another language. 13 Data at scale: how do you store and read terabytes? HDF5, checkpointing, parallel input and output, and data formats for sharing. 14 Verification, validation and reproducibility: how do you know a code is right? The method of manufactured solutions, convergence tests, benchmarks, continuous integration and the archiving of code.

**Experiments.** Computational experiments with published references: the Sod shock tube against its exact Riemann solution; the Taylor-Green vortex at Reynolds number 1600 against the reference solutions of the International Workshop on High-Order CFD Methods; the lid-driven cavity against Ghia, Ghia and Shin (1982); a cold-plasma two-stream instability against its linear growth rate; a cosmological-style N-body run against published halo statistics at low resolution; strong and weak scaling measured on a multi-core server and on a small cluster. Open data for verification: the Johns Hopkins Turbulence Databases for comparison of turbulence statistics. The TOP500 list gives the context of the largest machines: Frontier was the first exascale system (2022), El Capitan led the list from November 2024, and JUPITER became the first European exascale system in 2025.

**Simulations.** `roofline`: measures memory bandwidth and floating-point rate of the reader's machine; the stream benchmark gives the bandwidth roof. `cg`: conjugate gradient on the Poisson matrix; the number of iterations grows as the square root of the condition number, as theory predicts. `multigrid`: V-cycle multigrid; the convergence factor per cycle is independent of the grid size and the total work is linear. `spectral`: a pseudospectral Navier-Stokes solver; the Taylor-Green kinetic energy decay agrees with the reference data. `godunov`: finite-volume Euler equations; the Sod solution converges at first order in the L1 norm near the shock, as expected. `fem`: Poisson on an unstructured mesh; the error falls at the predicted order. `fmm`: Barnes-Hut and fast multipole forces against direct summation; the error falls with the opening angle as predicted. `pic`: a one-dimensional electrostatic PIC code; the two-stream growth rate matches linear theory. `mms`: the manufactured-solution test of the milestone solver, part of `go test`.

**Recent research.** Exascale computing arrived with Frontier (2022), El Capitan (2024) and JUPITER (2025), all built on GPU accelerators; it moved physics codes towards GPU-first design and mixed precision, which the HPL-MxP benchmark measures. Performance-portable programming models and the verification of codes on new hardware are active topics. Machine-learned surrogates and solvers now compete with classical methods in some fields (F12). Open problems: algorithms whose cost grows linearly with problem size for multiscale problems, bit-for-bit reproducibility on parallel hardware, and the energy cost of large simulations.

**Sources.** Saad, *Iterative Methods for Sparse Linear Systems* (2nd edition, 2003); Trefethen, *Spectral Methods in MATLAB* (2000), whose programs the reader rewrites in Go; LeVeque, *Finite Volume Methods for Hyperbolic Problems* (2002); Hockney and Eastwood, *Computer Simulation Using Particles* (1988).

**Lean.** Little support for the programs, because floating-point arithmetic and parallel execution have no verified model in Mathlib. Lean boxes check the mathematics of the schemes: conservation in a finite-volume scheme is a telescoping sum, the conjugate gradient directions are conjugate (a finite-dimensional inner-product argument), and the Fourier symbols of finite-difference stencils give the von Neumann stability condition. Convergence theorems for multigrid and finite elements are long-term targets.

**Links.** Math 3.0: math3:C3 (numerical linear algebra), math3:C10 (numerical PDE), math3:C13 (Monte Carlo methods), math3:D12 (algorithms). Opens: F12, R7, C9, C14, H10, B11.

### F12 Machine Learning for Physics

```yaml
code: F12
title: Machine Learning for Physics
slug: machine-learning-for-physics
shelf: F
level: graduate
prereqs: [F6]
math3: [math3:C12]
pages: 420
physh: ["Interdisciplinary Physics", "General Physics"]
status: planned
state: 2026-12
```

**Why read it.** Machine learning now finds particles in detector data, classifies galaxies, forecasts the weather, represents quantum wave functions and suggests equations from data. It is also easy to misuse. This volume teaches the methods from their foundations, with every algorithm written in Go from scratch first, and it applies them to physics problems with known answers so that you can see when they work and when they fail.

**Milestone.** The ground state of the transverse-field Ising chain represented by a neural network (a neural quantum state) and found by variational Monte Carlo, with the energy and the critical point compared with the exact solution and with exact diagonalization.

**Chapters.** 1 Learning from data: what does it mean for a machine to learn? Models, loss functions, generalization and the bias-variance trade-off, recalled from F6. 2 Automatic differentiation: how does a computer compute a gradient exactly? Forward and reverse mode, written from scratch in Go. 3 Linear models and kernels: what can be learned without a neural network? Regression, regularization, kernel methods and Gaussian processes. 4 Neural networks: what can a network represent? Layers, activation functions, backpropagation and training by stochastic gradient descent. 5 Convolutional networks: how does a network see an image? Convolutions, pooling and the classification of galaxies and detector images. 6 Graph networks and symmetry: how do you build physics into a network? Invariant and equivariant networks, graph neural networks for particles and molecules. 7 Generative models: can a network simulate physics? Variational autoencoders, normalizing flows and diffusion models, with fast detector simulation and lattice field sampling. 8 Physics-informed learning: can a network solve a differential equation? Physics-informed neural networks and neural operators, and their limits. 9 Neural quantum states: can a network represent a wave function? Variational Monte Carlo with neural networks. 10 Phases of matter from data: can a machine find a phase transition? Supervised and unsupervised detection of phases in Ising and other models. 11 Discovering equations: can a machine find a law of physics? Symbolic regression and sparse regression of dynamics. 12 Simulation-based inference: how do you fit a model whose likelihood cannot be computed? Neural posterior estimation and likelihood-ratio estimation. 13 Anomaly detection: how do you search for new physics without a model? Unsupervised and weakly supervised searches. 14 Reliability: when should you not trust a network? Uncertainty quantification, distribution shift, interpretability and the honest reporting of machine-learning results.

**Experiments.** Open data sets: Galaxy Zoo 2 classifications (Willett and colleagues, 2013) with Sloan Digital Sky Survey images; the top-quark tagging reference data set (Kasieczka and colleagues, SciPost Physics 2019) and the LHC Olympics 2020 data on Zenodo; jets from the CERN Open Data portal; the QM9 data set of small molecules (Ramakrishnan and colleagues, Scientific Data 2014); the Materials Project for property prediction; Gravity Spy classifications of LIGO glitches; ERA5 reanalysis data (Copernicus Climate Change Service) for a small weather-forecast model, as a scaled-down version of GraphCast (Lam and colleagues, Science 2023). The programs train on a laptop or a single server; no rented hardware is assumed.

**Simulations.** `autodiff`: reverse-mode automatic differentiation in Go; gradients agree with finite differences and with analytic gradients to rounding error. `gp`: Gaussian-process regression; on data from a known function the posterior covers the truth at the stated rate. `mlp`: a multilayer perceptron with backpropagation; it fits the energy levels of the anharmonic oscillator and fails outside the training range, as expected. `cnn`: a small convolutional network on Galaxy Zoo images; its accuracy is reported with a held-out test set. `pinn`: a physics-informed network for the heat equation; the error against the exact solution is reported and compared with a finite-difference solver of the same cost. `nqs`: a restricted Boltzmann machine for the transverse-field Ising chain; the energy agrees with the exact solution to the stated accuracy. `phases`: a classifier trained on Ising configurations; the transition temperature it finds agrees with Onsager's value. `symreg`: symbolic regression on synthetic data from known laws; it recovers Kepler's third law from the planetary data. `sbi`: neural posterior estimation for a toy model with a known likelihood; the posteriors agree with MCMC.

**Recent research.** Neural quantum states (Carleo and Troyer, Science 2017) and the detection of phases by neural networks (Carrasquilla and Melko, Nature Physics 2017) started much of the field in condensed matter. Physics-informed neural networks (Raissi, Perdikaris and Karniadakis, Journal of Computational Physics 2019) and symbolic regression (Udrescu and Tegmark, Science Advances 2020) brought learning to differential equations and laws. Simulation-based inference (Cranmer, Brehmer and Louppe, Proceedings of the National Academy of Sciences 2020) is now used in particle physics and cosmology. Learned weather models (GraphCast, Science 2023; GenCast, Nature 2024) match or beat operational forecasts at medium range. Deep reinforcement learning controlled the plasma shape of the TCV tokamak (Degrave and colleagues, Nature 2022). The 2024 Nobel Prize in Physics went to Hopfield and Hinton for foundations of machine learning with neural networks, and the 2024 Nobel Prize in Chemistry in part to Hassabis and Jumper for protein structure prediction. Open problems: reliable uncertainties, extrapolation outside the training data, and physical understanding from trained models.

**Sources.** Mehta and colleagues, "A high-bias, low-variance introduction to machine learning for physicists" (Physics Reports 2019); Carleo and colleagues, "Machine learning and the physical sciences" (Reviews of Modern Physics 2019); Goodfellow, Bengio and Courville, *Deep Learning* (2016); Bishop, *Pattern Recognition and Machine Learning* (2006).

**Lean.** Mathlib has the chain rule for Fréchet derivatives, so a Lean box proves that reverse-mode differentiation of a composition gives the gradient; the gradient of the squared loss of a linear model and the convexity of that loss are also Lean boxes. Generalization bounds, the convergence of stochastic gradient descent for networks and the approximation theorems have little support in Mathlib today.

**Links.** Math 3.0: math3:C12 (mathematics of machine learning), math3:C29 (theory of deep learning), math3:C28 (scientific machine learning), math3:P7 (mathematical statistics), math3:X13 (mathematics and machine learning). Opens: T11; recalled by X6.

### F13 Philosophy of Physics

```yaml
code: F13
title: Philosophy of Physics
slug: philosophy-of-physics
shelf: F
level: graduate
prereqs: [F7, Q3, R2]
math3: []
pages: 380
physh: ["General Physics"]
status: planned
state: 2026-12
```

**Why read it.** Physics raises questions that its equations do not answer. What is time, and why does it have a direction? What happens in a quantum measurement? Is space a thing? What is a law of nature? This volume treats these questions with the care of physics: each one is stated precisely, the main answers are given with their costs, and each is tied to the experiments that bear on it. You will not get final answers, but you will be able to argue well about them.

**Milestone.** The measurement problem of quantum mechanics stated as a precise inconsistency of three claims, with the main solutions (collapse theories, Bohmian mechanics, the many-worlds interpretation and the operational views) compared on the same examples; and the arrow of time derived from the past hypothesis in a model that the reader simulates.

**Chapters.** Part I, Space, time and motion. 1 Absolute and relational space: is space a thing? Newton's bucket, the Leibniz-Clarke correspondence and Mach. 2 Spacetime: what did relativity change? Simultaneity, the geometry of Minkowski spacetime and the reality of the future. 3 General covariance: what does the hole argument show? Einstein's hole argument, diffeomorphism invariance and substantivalism. Part II, Time and probability. 4 The arrow of time: why does entropy increase in one direction? Boltzmann, the reversibility and recurrence objections and the past hypothesis. 5 Probability in physics: what is a probability in a deterministic world? Frequentist, propensity and Bayesian views, and typicality. Part III, The quantum world. 6 The measurement problem: why does a measurement have one result? The problem stated, and decoherence and why it is not enough alone. 7 Solutions: what are the options? Collapse theories (GRW), Bohmian mechanics, Everett and the operational views (QBism, relational quantum mechanics). 8 Nonlocality: what did Bell prove? Bell's theorem, its assumptions and the loophole-free tests. 9 Contextuality and no-go theorems: what can a hidden-variable theory not do? Kochen-Specker, the PBR theorem and the Wigner's friend theorems. Part IV, Laws and theories. 10 Symmetry and gauge: is gauge symmetry a real symmetry? Gauge freedom, surplus structure and the Aharonov-Bohm effect. 11 Laws of nature: what makes a law a law? Regularity, necessity and the best-system account. 12 Reduction and emergence: is thermodynamics reducible to mechanics? Reduction, multiple realizability and emergent phenomena such as phase transitions. 13 Theory choice: how does evidence choose between theories? Underdetermination, realism and its critics, naturalness and fine-tuning. 14 Quantum gravity: what is at stake? The problem of time, the nature of spacetime and tests of the quantum nature of gravity.

**Experiments.** Experiments that bear on the questions, with published data: the loophole-free Bell tests of 2015 (Hensen and colleagues, Nature; Giustina and colleagues and Shalm and colleagues, Physical Review Letters), with the CHSH value of the Delft test recomputed from its published counts; the delayed-choice experiment of Jacques and colleagues (Science 2007); the interference of molecules of about 2000 atoms (Fein and colleagues, Nature Physics 2019) as a test of collapse models; the extended Wigner's friend experiments (Proietti and colleagues, Science Advances 2019; Bong and colleagues, Nature Physics 2020); the experiments of 2022 that tested quantum theory with real numbers, after the proposal of Renou and colleagues (Nature 2021); the MICROSCOPE test of the equivalence principle (Touboul and colleagues, Physical Review Letters 2022); and the proposals to test gravitationally induced entanglement (Bose and colleagues; Marletto and Vedral; both Physical Review Letters 2017).

**Simulations.** `chsh`: local hidden-variable models and the quantum correlations of a singlet; no local model exceeds 2, and the quantum value reaches 2√2 (Tsirelson's bound). `kacring`: the Kac ring model of the arrow of time; the coarse-grained entropy rises from a low-entropy start, and the exact recurrence after 2N steps shows the role of the initial condition. `ehrenfest`: the Ehrenfest urn; the mean recurrence time of a low-entropy state agrees with Kac's formula. `decohere`: a spin coupled to a bath of spins; the off-diagonal elements of the reduced density matrix decay at the predicted rate, while the global state stays pure. `bohm`: Bohmian trajectories in a double slit; their distribution reproduces the Born rule when it starts in equilibrium. `grw`: a GRW collapse model; the collapse rate grows with the number of particles as the model states.

**Recent research.** The loophole-free Bell tests of 2015 closed the main experimental gaps, and the 2022 Nobel Prize in Physics went to Aspect, Clauser and Zeilinger. New no-go theorems sharpened the measurement problem: the PBR theorem on the reality of the wave function (Pusey, Barrett and Rudolph, Nature Physics 2012) and the extended Wigner's friend theorem of Frauchiger and Renner (Nature Communications 2018), with the experiments that followed. Proposals to detect gravitationally induced entanglement (2017) moved the question of quantum gravity towards the laboratory. In philosophy, the debates on the hole argument (for example Weatherall, British Journal for the Philosophy of Science 2018), on the past hypothesis and on the status of probability in Everettian quantum mechanics (Wallace, 2012) remain active. Open problems: the measurement problem itself, the nature of time in quantum gravity, and the meaning of probability in physics.

**Sources.** Maudlin, *Philosophy of Physics: Space and Time* (2012); Maudlin, *Philosophy of Physics: Quantum Theory* (2019); Albert, *Time and Chance* (2000); Butterfield and Earman (editors), *Philosophy of Physics* (2007).

**Lean.** Little support for the philosophical arguments, which are not formal. Some theorems in the volume are finite and can be checked: the classical bound of the CHSH inequality (an enumeration of 16 deterministic strategies), the quantum value for the singlet as a matrix computation, and the recurrence of the Kac ring as a statement about permutations. Lean is also useful as a model of a precise argument: the chapter on the measurement problem states its three claims as hypotheses and shows their inconsistency in a Lean box.

**Links.** Math 3.0: math3:P3 (probability theory), math3:N16 (ergodic theory, for chapter 4), math3:G8 (Riemannian geometry, for chapter 3). Recalled by Q15 and X9.

### F14 History of Physics since 1945

```yaml
code: F14
title: History of Physics since 1945
slug: history-of-physics-since-1945
shelf: F
level: graduate
prereqs: [F7, H1]
math3: []
pages: 420
physh: ["General Physics"]
status: planned
state: 2026-12
```

**Why read it.** After 1945 physics changed in scale and in its place in society. Teams grew from a few people to thousands, budgets came from states, and new institutions such as CERN were founded. The Standard Model, the laser, the transistor and modern cosmology were all made in this period. This volume tells that history from its primary sources: papers, archives, laboratory records and the oral histories of the physicists themselves. You reproduce key results from their published data, and you learn to read a collaboration paper as a historical document.

**Milestone.** The making of the Standard Model, from the renormalization of QED to the discovery of the Higgs boson in 2012, told from primary sources, with six key measurements reproduced from their published data; and an essay that uses archival and oral-history sources to explain one decision of big science.

**Chapters.** 1 Sources for recent history: how do you write the history of events whose actors are alive? Archives, oral histories, collaboration records and the 50-year rule of the Nobel archives. 2 After the bomb: how did physics become a matter of state? Postwar funding, national laboratories and the founding of CERN in 1954. 3 Quantum electrodynamics: how was renormalization accepted? Shelter Island (1947), Schwinger, Tomonaga, Feynman and Dyson. 4 Solid state and the transistor: how did quantum physics become industry? The transistor at Bell Labs (1947), BCS theory (1957) and the rise of condensed matter physics. 5 Masers and lasers: how did a new light source come from microwave physics? Townes, Basov, Prokhorov, Maiman (1960) and the patent dispute. 6 Parity and the weak force: how did a symmetry fall? Lee and Yang, and the experiment of Wu and colleagues (1957). 7 The particle zoo and the quarks: how did order come from hundreds of particles? Accelerators, bubble chambers, the eightfold way and deep inelastic scattering at SLAC. 8 The Standard Model: how did the electroweak theory and QCD become accepted? Neutral currents (1973), the J/ψ (1974), the W and Z (1983) and the top quark (1995). 9 Cosmology becomes a science: how did the big bang win? The microwave background (1965), COBE (1990s), and the acceleration of the universe (1998). 10 Neutrinos: why did the solar neutrino problem take thirty years? Reines and Cowan (1956), Davis's Homestake experiment, Super-Kamiokande (1998) and SNO (2001 to 2002). 11 Images and logic: how did detectors shape physics? The traditions of image and counting instruments, and the culture of large collaborations. 12 Physics in society: who did physics, and who was left out? Women in physics, the Cold War, physics in the Global South, and debates on nuclear weapons and energy. 13 The Higgs boson and gravitational waves: how do thousands of people make one discovery? ATLAS and CMS (2012), LIGO and Virgo (2015 to 2016), and the authorship of large papers. 14 Physics now: how will historians see the years since 2012? Quantum technology, the Event Horizon Telescope, the 2025 Nobel Prize for macroscopic quantum effects in circuits, and the methods for writing the history of the present.

**Experiments.** Reproductions from published data: (1) the parity violation asymmetry of Wu and colleagues (Physical Review 1957) recomputed from the published counting rates; (2) the excess antenna temperature of Penzias and Wilson (Astrophysical Journal 1965) and the COBE FIRAS spectrum of the microwave background, fitted with a blackbody (data on NASA's LAMBDA archive); (3) the neutrino burst of supernova 1987A from the published Kamiokande-II and IMB event times and energies, with a cooling time fitted; (4) the zenith-angle distribution of atmospheric muon neutrinos from Super-Kamiokande (Physical Review Letters 1998), compared with the oscillation hypothesis; (5) the supernova distances of the High-Z and Supernova Cosmology Project teams (1998 to 1999), refitted for the deceleration parameter; (6) the orbital decay of the Hulse-Taylor binary pulsar from the published timing results, against the prediction of general relativity; (7) the diphoton and four-lepton spectra of the 2012 Higgs papers (Physics Letters B 2012) as published, and the GW150914 strain from GWOSC. Archives and oral histories: the oral histories of the AIP Niels Bohr Library and Archives; the CERN Archive and the CERN Document Server; the Nobel lectures and the Nobel nomination archive (open after 50 years); the SLAC and Fermilab history collections; arXiv (from 1991) as a source on how papers changed.

**Simulations.** `wu1957`: the asymmetry and its uncertainty from the published rates. `firas`: a blackbody fit to the FIRAS spectrum; the temperature agrees with 2.725 K within the published uncertainty. `sn1987a`: a likelihood fit of a cooling model to the neutrino events; the energy release agrees with the binding energy of a neutron star in order of magnitude. `superk`: a two-flavour oscillation fit to the zenith-angle data; the fitted Δm² agrees with the published range. `hulsetaylor`: the cumulative shift of periastron time against the quadrupole formula. `authors`: counts of authors per paper in selected journals over time from published bibliographic data, with the rise of large collaborations shown.

**Recent research.** History of recent physics grows with access to sources. The Nobel nomination archive now covers nominations up to about 1975, and has been used to study prizes and the people left out, such as Lise Meitner (Crawford, Sime and Walker, Physics Today 1997). Studies of large collaborations include Collins's account of the first gravitational-wave detection (*Gravity's Kiss*, 2017). Kaiser studied the role of countercultural groups in the revival of quantum foundations (*How the Hippies Saved Physics*, 2011). The United Nations declared 2025 the International Year of Quantum Science and Technology, one hundred years after Heisenberg's first paper, with new historical work on the founding of quantum mechanics. The 2025 Nobel Prize in Physics (Clarke, Devoret and Martinis, for experiments of 1984 to 1985) gives an example of a result whose meaning grew with quantum technology. Open problems: writing the history of collaborations with thousands of members, the preservation of digital records, and a global history of physics beyond Europe and North America.

**Sources.** Kragh, *Quantum Generations: A History of Physics in the Twentieth Century* (1999); Galison, *Image and Logic: A Material Culture of Microphysics* (1997); Hoddeson, Brown, Riordan and Dresden (editors), *The Rise of the Standard Model* (1997); Kaiser, *Drawing Theories Apart* (2005).

**Lean.** Little support, because history is not a deductive subject. The derivations of the period (renormalization, the electroweak theory, the Friedmann equations) have their Lean boxes in their home volumes on the H, R and A shelves, and this volume links to them.

**Links.** Math 3.0: none needed. Recalled by F15 and X9.

### F15 Doing Research in Physics

```yaml
code: F15
title: Doing Research in Physics
slug: doing-research-in-physics
shelf: F
level: graduate
prereqs: [F6]
math3: []
pages: 300
physh: ["General Physics", "Interdisciplinary Physics"]
status: planned
state: 2026-12
```

**Why read it.** You can do real research without a university post. Most of the data, papers and code of physics are now open, and many results can be checked by anyone with a laptop. This volume is for the self-learner who wants to read papers, reproduce them and add to open science. It teaches you how to find and read papers, how to reproduce a result from open data and code, how to write and share your own work, and how to take part in collaborations and citizen science with care and honesty.

**Milestone.** A published result reproduced from open data with your own Go code, documented and archived with a persistent identifier (for example on Zenodo), with a short report in the form of a paper that states what agrees, what does not and why.

**Chapters.** 1 How research works: what does a physicist do all day? Questions, methods, collaborations and the life cycle of a result. 2 Finding papers: how do you find the work that matters? arXiv, INSPIRE-HEP, the NASA Astrophysics Data System, Google Scholar, review articles and citation trails. 3 Reading a paper: how do you read a paper in an hour? The structure of a paper, the figures first, the checks to make and the questions to ask. 4 Reproduction: how do you check a published result? Data, code and methods, with the levels of reproduction and replication. 5 Open data: where are the data of physics? HEPData, CERN Open Data, GWOSC, MAST, SDSS, the Planck Legacy Archive, the Materials Project and the FAIR principles. 6 Tools of the trade: how do you keep a project in order? Git, Go modules, testing, notebooks and lab records, and LaTeX. 7 Writing a paper: how do you say what you found? Structure, figures, uncertainty and the honest statement of limits. 8 Publishing: what happens after you submit? Preprints, peer review, open access, licences and identifiers (DOI, ORCID). 9 Talks and posters: how do you explain your work in ten minutes? Planning a talk, slides that work, and questions. 10 Integrity: what can go wrong? Errors, retractions and misconduct, with the cases of Schön, OPERA, BICEP2, Dias and LK-99. 11 Citizen science and collaborations: how can an amateur contribute? Zooniverse projects, Einstein@Home, Gravity Spy, open-source physics codes and amateur astronomy. 12 Contributing to libraries: how do you add to shared code and proofs? Contributions to open-source physics software and to Physlib, with review and testing. 13 A research plan: what will you work on? Choosing a question, estimating the effort and finding collaborators and mentors.

**Experiments.** Reproductions from open data, each a worked example: (1) the matched-filter detection of GW150914 from the GWOSC data and tutorials; (2) the Higgs four-lepton peak from the CERN Open Data example (after F6); (3) a figure of a recent paper rebuilt from its HEPData record; (4) the Hubble diagram from the Pantheon+ data release; (5) a planet's transit from TESS data in MAST, with its parameters compared with the NASA Exoplanet Archive. Citizen science: classifications on Zooniverse (Galaxy Zoo, Gravity Spy), computing time for Einstein@Home, which found new pulsars (Knispel and colleagues, Science 2010), and asteroid observations reported to the Minor Planet Center (M9). Open-science practice: depositing code and data on Zenodo, and a pull request to an open-source physics project or to Physlib.

**Simulations.** The programs of this volume are tools for research. `arxivfeed`: reads the public arXiv listing interface and filters new papers by keyword; it is checked against the arXiv web listing for a given day. `hepdata`: downloads a HEPData record and redraws a figure; the redrawn points agree with the published table. `repro`: a template for a reproducible Go project with tests, a fixed random seed and a script that rebuilds every figure from raw data; the check is that a clean machine rebuilds the same figures. `bibcheck`: checks that each reference in a paper has a DOI or an arXiv identifier that resolves.

**Recent research.** Open science is now policy: the FAIR principles (Wilkinson and colleagues, Scientific Data 2016), the UNESCO Recommendation on Open Science (2021), and open-access programmes in physics such as SCOAP3 (from 2014). The report of the US National Academies on reproducibility and replicability (2019) set common terms. Physics has had public failures of replication and integrity: the superluminal neutrino claim of OPERA (2011, traced to a faulty connector in 2012), the BICEP2 claim of primordial gravitational waves (2014, explained by dust in a joint analysis with Planck in 2015), the retraction by Nature of the room-temperature superconductivity papers of Dias and colleagues (2022 and 2023), and the claim of LK-99 (2023), which replications explained by impurities such as copper sulfide. Citizen science has produced real discoveries, from Einstein@Home pulsars (2010) to Galaxy Zoo objects. Open problems: credit for software and data, the cost of open access for authors, and the review of very large papers and codes.

**Sources.** National Academies of Sciences, Engineering, and Medicine, *Reproducibility and Replicability in Science* (2019); Wilkinson and colleagues, "The FAIR Guiding Principles for scientific data management and stewardship" (Scientific Data 2016); Alley, *The Craft of Scientific Writing* (4th edition, 2018).

**Lean.** Lean appears here as a tool of open science. A formal proof is a result that anyone can check, and Physlib is an open project that accepts contributions. Chapter 12 takes the reader through a contribution: stating a result from one of the reader's volumes, proving it with Mathlib and Physlib, and opening a pull request. The research process itself has little support.

**Links.** Math 3.0: none needed beyond F6. Recalled by every graduate and research volume, which ask the reader to reproduce a published result.

### F16 How People Learn Physics

```yaml
code: F16
title: How People Learn Physics
slug: how-people-learn-physics
shelf: F
level: graduate
prereqs: [F6]
math3: []
pages: 350
physh: ["Physics Education Research"]
status: planned
state: 2026-12
```

**Why read it.** Physics is hard to learn for reasons that are now well measured. Students who can solve the problems at the end of a chapter often still believe that motion needs a force. This volume teaches what physics education research has found about how people learn physics, how the field measures learning, and which ways of teaching work better than a lecture. It is for anyone who teaches physics, for a self-learner who wants to learn better, and for a physicist who wants to start research in the field. It is also the reason for the design of this handbook: the "predict" step, the misconceptions and the labs of every chapter come from the results of this volume.

**Milestone.** The result of Hake (American Journal of Physics 1998) reproduced from published data: the normalized gain on the Force Concept Inventory for traditional and interactive-engagement courses (about 0.23 against 0.48), with the uncertainty, the spread between courses, and a critical reading of what the comparison can and cannot show.

**Chapters.** 1 The puzzle: why do good students fail simple questions? The first studies of student ideas in mechanics and electricity. 2 Student ideas: what does a learner bring to the first class? Misconceptions, knowledge in pieces, and the debate between the two views. 3 Measuring understanding: how do you test a concept and not a formula? Concept inventories (the Force Concept Inventory, the Force and Motion Conceptual Evaluation, the Conceptual Survey of Electricity and Magnetism), their design and their validity. 4 Statistics of learning: how do you compare two courses? Normalized gain, effect sizes, item response theory, and the problems of pre and post tests. 5 Active learning: what works better than a lecture? Peer Instruction, tutorials, modelling instruction and studio physics, with the meta-analysis of Freeman and colleagues (PNAS 2014). 6 Problem solving: what do experts do that novices do not? Expert and novice categorization, worked examples, and the use of representations. 7 Labs: what do labs teach? Labs that confirm against labs that ask students to decide, with the studies of Holmes, Wieman and Bonn (PNAS 2015). 8 Attitudes and identity: what makes a student stay in physics? The Colorado Learning Attitudes about Science Survey, belonging, and the gaps between groups. 9 Self-study: how does a learner without a teacher learn well? Retrieval practice, spacing, interleaving and self-explanation, from cognitive science. 10 Technology: do simulations and tools help? PhET, phone labs, online homework, and language models in physics courses. 11 Teaching the hard topics: where are the known difficulties of each area? Mechanics, circuits, waves, thermal physics and quantum mechanics, with the main papers for each. 12 From results to a course: how do you design a course from evidence? Learning goals, backward design and assessment.

**Experiments.** The labs of this volume are studies with people, and each one follows the rules of research ethics of chapter 4 (informed consent, no names in the data). (1) Give the Force Concept Inventory, or a free inventory of the same kind, before and after a short course that a friend or a group takes, and compute the gain with its uncertainty. (2) Interview two learners with a "predict, observe, explain" task on a falling object and classify their ideas. (3) Compare two ways to study one chapter of M1 (rereading and retrieval practice) on yourself over two weeks, with a test at the end. Real data: published gain data of Hake (1998) as tabulated in the paper; the data and supplement of Freeman and colleagues (2014); open data sets of Physical Review Physics Education Research where the authors publish them.

**Simulations.** `gain`: computes normalized gains, effect sizes and their bootstrap uncertainties from pre and post scores; it is checked against the published numbers of Hake (1998). `irt`: fits a two-parameter item response model to simulated test answers; the check is that it recovers the parameters used to make the data. `meta`: a random-effects meta-analysis; the check is the pooled effect of a published table.

**Recent research.** Physical Review Physics Education Research (the journal took this name in 2016) and the annual Physics Education Research Conference publish the field. Main lines of current work: the use of large language models by students and teachers, and their scores on concept inventories and course exams (for example Kortemeyer, Physical Review Physics Education Research 2023); labs that teach decisions and not confirmation; the measurement of belonging and of gaps between groups; and the reproducibility of results in education research. Open problems: how to measure deep understanding at scale, how far results from one country and one kind of university transfer to others, and how self-learners outside a course learn physics.

**Sources.** Redish, *Teaching Physics with the Physics Suite* (2003); Mazur, *Peer Instruction: A User's Manual* (1997); McDermott, Shaffer and the Physics Education Group, *Tutorials in Introductory Physics* (2002); Docktor and Mestre, "Synthesis of discipline-based education research in physics" (Physical Review Special Topics, Physics Education Research 2014).

**Lean.** Little support. The volume is about people and data, not about derivations. The statistics of chapter 4 use the probability of Mathlib only in the background, through F6.

**Links.** Math 3.0: none beyond the statistics of F6. Recalled by the "predict" step and the misconception parts of every volume (../40-the-chapter.md), and by S-school.md. Opens F17.

## Research

### F17 Research in Physics Education

```yaml
code: F17
title: Research in Physics Education
slug: research-in-physics-education
shelf: F
level: research
prereqs: [F16, F15]
math3: []
pages: 350
physh: ["Physics Education Research", "Interdisciplinary Physics"]
status: planned
state: 2026-12
```

**Why read it.** This volume takes a reader from the results of F16 to the research front of physics education research in December 2026. It teaches the methods of the field (quantitative, qualitative and mixed), the main theories of learning that the field uses, and the open questions, so that the reader can design, run and publish a study.

**Milestone.** A study designed and run by the reader, with a research question, a method chosen for it, the approval or the ethics plan that its setting needs, the data, the analysis and a report in the form of a paper for Physical Review Physics Education Research, archived with its data where consent allows.

**Chapters.** 1 The field: what questions does physics education research ask? Its history from the 1970s, its journals and conferences. 2 Theories of learning: what models of the mind does the field use? Conceptual change, resources and framing, sociocultural theory and cognitive load. 3 Quantitative methods: how do you test a claim about learning? Design of studies, randomized and quasi-experimental designs, power, and multilevel models. 4 Measurement: how do you build a valid test? Item response theory, validity and reliability, and the development of a concept inventory. 5 Qualitative methods: how do you study what students think? Interviews, think-aloud protocols, coding, and the reliability of coding. 6 Learning analytics: what can large data sets of student work show? Online homework logs, clickstreams and their limits. 7 Equity and identity: who studies physics, and why? The research on representation, belonging and stereotype threat, and its debates. 8 Upper-division and graduate learning: how do students learn quantum mechanics and electrodynamics? The research on advanced courses. 9 Labs and experimental skills: how do students learn to do experiments? 10 Artificial intelligence in physics learning: what do language models change? Studies of tutoring, assessment and cheating. 11 Replication and open science in education research: which results hold? 12 Doing a study: a full project from question to paper.

**Experiments.** A study of the reader's own, with the plan of chapter 12. Secondary analyses of open data: a reanalysis of the meta-analysis data of Freeman and colleagues (2014) with a test for publication bias; an item response analysis of a published, openly licensed concept inventory data set where one is available. The ethics plan comes first in each case.

**Simulations.** `power`: computes the power of a two-group and a multilevel design by simulation; checked against the closed formula for two groups. `irt2`: fits two- and three-parameter item response models; the check is the recovery of known parameters. `bias`: funnel plots and trim-and-fill for a meta-analysis; checked on a published example.

**Recent research.** The field asks how language models change learning and assessment, how to teach experimental decisions in labs, how to measure and close the gaps between groups of students, and how to teach quantum mechanics and quantum information to the growing number of students who need them. It also studies its own reliability: preregistration and replication studies are new in the field. Open problems: theories that predict and not only describe learning, causal results at scale, and the learning of self-learners outside courses, the reader of this handbook.

**Sources.** Docktor and Mestre (2014, as in F16); the *Getting Started in PER* reviews of the American Association of Physics Teachers; Creswell and Creswell, *Research Design: Qualitative, Quantitative, and Mixed Methods Approaches* (5th edition, 2018).

**Lean.** Little support. The volume is about people and data.

**Links.** Math 3.0: none beyond the statistics of F6. Recalls F16 and F15. Feeds back into the design of this handbook (../48-quality.md).

## Coverage

The `physh` fields of shelf F cover four APS PhySH disciplines. The table gives the volumes at each level; coverage.md has the full table across all shelves.

| PhySH discipline | Undergraduate | Graduate | Research |
| --- | --- | --- | --- |
| General Physics | F1, F2, F3, F4, F5, F6, F7, F8 | F9, F10, F11, F12, F13, F14, F15 | |
| Interdisciplinary Physics | | F11, F12, F15 | |
| Particles & Fields | | F9 | |
| Condensed Matter, Materials & Applied Physics | | F9 | |

General Physics has its main home here. In PhySH this discipline holds foundations, metrology, history and the methods of physics, which are the subjects of this shelf. Shelf F has graduate volumes for it (F13 and F14, and the methods volumes) but no research volume; its research homes are Q15 Foundations of Quantum Mechanics and X9 Open Problems of Physics in 2026. Interdisciplinary Physics gets graduate volumes here through computation and machine learning (F11, F12) and research practice (F15). Particles & Fields and Condensed Matter get the group theory and topology of F9. The shelf does not cover Physics Education Research, which has no home in the catalogue; proposed change 1 gives it one.

## Concept homes

Each concept below has its home on shelf F: the volume that defines and explains it in full. Other volumes recall it in a paragraph and link here. Concepts used here but homed elsewhere are linked, not re-homed: Fourier series of a vibrating string and normal modes as physics (M2), the Euler-Lagrange equations of mechanics (M3), Johnson noise, shot noise and lock-in detection (E2), interferometers and Fourier optics (E3), the Kramers-Kronig relations (E5), the Ising model and its phase transition as physics (T2, T4), the quantum geometric (Berry) phase and the angular momentum algebra of quantum mechanics (Q3), WKB and perturbation theory in quantum mechanics (Q2, Q3), particle-in-cell physics of plasmas (E8), symplectic integrators in theory (M8), orbit determination (M9), the Foucault pendulum (M1), the method of images and multipole expansions (E4), matched filtering of signals (R5), finite-size scaling (T4), Onsager's solution and Tracy-Widom laws in growth (T8), Perrin's measurement of Avogadro's number (T2), the Millikan experiment (E1), the Hulse-Taylor pulsar (R2), and the Kochen-Specker, PBR and Wigner's friend theorems (Q15).

| Concept | Home |
| --- | --- |
| Fermi problems and order-of-magnitude estimation | F1 |
| Dimensional analysis, dimensional homogeneity | F1 |
| Buckingham pi theorem | F1 |
| Similarity and dimensionless numbers (as a general method) | F1 |
| Square-cube law, allometric scaling, Kleiber's law | F1 |
| Power-law fitting and its pitfalls | F1 |
| Self-similar solutions, Taylor-Sedov blast wave | F1 |
| The SI and its 2019 redefinition | F2 |
| Type A and Type B uncertainty, the GUM method, uncertainty budget | F2 |
| Law of propagation of uncertainty, sensitivity coefficients | F2 |
| Covariance and correlation of measured quantities | F2 |
| Weighted mean, Birge ratio | F2 |
| Linear least squares and the chi-square test | F2 |
| Monte Carlo propagation of uncertainty (JCGM 101) | F2 |
| Expanded uncertainty and coverage factor | F2 |
| Vector calculus: gradient, divergence, curl, integral theorems (as methods) | F3 |
| Curvilinear coordinates | F3 |
| Matrices and eigenvalue problems (as methods) | F3 |
| First- and second-order linear ODEs (as methods) | F3 |
| Fourier series (as a method), Gibbs phenomenon | F3 |
| Analytic functions, conformal maps, contour integration (as methods) | F4 |
| Fourier and Laplace transforms (as methods) | F4 |
| Dirac delta function and distributions (as a working tool) | F4 |
| Separation of variables, Sturm-Liouville problems | F4 |
| Legendre polynomials, spherical harmonics, Bessel functions (as methods) | F4 |
| Green's functions for ordinary differential equations and Poisson's equation (as a method) | F4 |
| Cartesian tensors | F4 |
| Calculus of variations (as a method), brachistochrone | F4 |
| Floating-point arithmetic and rounding error | F5 |
| Root finding, numerical differentiation, quadrature, Richardson extrapolation | F5 |
| Runge-Kutta and adaptive ODE integrators | F5 |
| Velocity Verlet and leapfrog integrators | F5 |
| Shooting and finite-difference eigenvalue methods | F5 |
| Fast Fourier transform | F5 |
| Finite-difference schemes for PDEs, von Neumann stability | F5 |
| Monte Carlo integration, pseudo-random numbers | F5 |
| Metropolis algorithm (as an algorithm) | F5 |
| Molecular dynamics (method) | F5 |
| Likelihood, maximum likelihood estimation | F6 |
| Bayesian inference, priors, posteriors, credible intervals | F6 |
| Markov chain Monte Carlo, Hamiltonian Monte Carlo | F6 |
| Autocorrelation time, bootstrap, jackknife, Monte Carlo error analysis | F6 |
| Hypothesis tests, p-values, the 5σ convention | F6 |
| Profile likelihood, nuisance parameters, CLs limits | F6 |
| Look-elsewhere effect, trials factor | F6 |
| Bayes factors and information criteria | F6 |
| Lomb-Scargle periodogram | F6 |
| Unfolding and deconvolution | F6 |
| Blind analysis | F6 |
| Historiography of physics, reading primary sources | F7 |
| History of physics to 1945 (the events and the debates) | F7 |
| Experimental design, null and differential methods | F8 |
| Sensors and transducers, signal conditioning, data acquisition | F8 |
| Feedback control and PID loops | F8 |
| Vacuum and cryogenic technique | F8 |
| Radiation detectors (as instruments), cloud chamber | F8 |
| Time and frequency measurement, Allan deviation | F8 |
| Calibration and traceability, the Kibble balance | F8 |
| Group representations, characters, selection rules from symmetry | F9 |
| Point groups and space groups | F9 |
| Lie groups and algebras for physics: SO(3), SU(2), SU(3), Lorentz and Poincaré groups | F9 |
| Gell-Mann-Okubo mass formula, eightfold way (group theory) | F9 |
| Wigner's classification of particles | F9 |
| Differential forms, fibre bundles, connections and curvature (for physics) | F9 |
| Classical holonomy, falling cat | F9 |
| Homotopy classification of topological defects | F9 |
| Chern numbers of bands (the mathematics), tenfold classification | F9 |
| Asymptotic series, optimal truncation, Stirling's formula | F10 |
| Laplace's method, stationary phase, steepest descent | F10 |
| Kelvin ship wake | F10 |
| Airy function, caustics, supernumerary rainbows | F10 |
| WKB method (general), connection formulas | F10 |
| Matched asymptotic expansions, multiple scales, averaging | F10 |
| Kapitza pendulum | F10 |
| Retarded, advanced and causal Green's functions, spectral representation | F10 |
| Lippmann-Schwinger equation and Born series (as methods) | F10 |
| Borel summation, Padé approximants, resurgence and transseries | F10 |
| Renormalization group for differential equations | F10 |
| Roofline model, parallel programming, domain decomposition | F11 |
| Krylov methods (CG, GMRES), preconditioning | F11 |
| Multigrid | F11 |
| Spectral methods | F11 |
| Finite-volume and Godunov methods, Riemann solvers | F11 |
| Finite element method | F11 |
| Barnes-Hut tree codes, fast multipole method | F11 |
| Particle-in-cell algorithm | F11 |
| Parallel random number generators | F11 |
| Method of manufactured solutions, code verification | F11 |
| Automatic differentiation | F12 |
| Gaussian processes, kernel methods | F12 |
| Neural networks, backpropagation, convolutional and graph networks | F12 |
| Equivariant networks | F12 |
| Normalizing flows, diffusion models (for physics) | F12 |
| Physics-informed neural networks, neural operators | F12 |
| Neural quantum states | F12 |
| Symbolic regression | F12 |
| Simulation-based inference | F12 |
| Anomaly detection in physics data | F12 |
| Absolute and relational space, the hole argument | F13 |
| Arrow of time, past hypothesis | F13 |
| Interpretations of probability in physics | F13 |
| The measurement problem and its proposed solutions | F13 |
| Laws of nature, reduction and emergence, underdetermination | F13 |
| History of physics since 1945 (the events and the debates) | F14 |
| Big science and large collaborations (history) | F14 |
| Reading and reproducing papers | F15 |
| Open data, FAIR principles, persistent identifiers | F15 |
| Reproducibility and replication | F15 |
| Research integrity, retractions and misconduct | F15 |
| Citizen science | F15 |
| Scientific writing and peer review | F15 |

## Proposed changes

Applied to the catalogue on 2026-12-17: all six items. F16 and F17 are now in the catalogue and planned above, and Physics Education Research has its graduate and research homes.

1. **Physics Education Research needs a home.** coverage.md reports that no volume covers this PhySH discipline, and asks for a graduate and a research volume on shelf F or X. Proposal: a new graduate volume F16 How People Learn Physics, prerequisites [F6], about 350 pages, PhySH "Physics Education Research", milestone: the Force Concept Inventory and its gains reproduced from published data, with the methods of the field; and a new research volume F17 Research in Physics Education, prerequisites [F16, F15], about 350 pages, PhySH "Physics Education Research" and "Interdisciplinary Physics", on current research and open data sets of the field. The handbook already uses the findings of this field in its design (../40-the-chapter.md), so the volumes would also document its own method.
2. **F10 opens nothing.** No volume has F10 as a prerequisite, yet C3 Quantum Many-Body Theory, H2 Quantum Field Theory and E5 Classical Electrodynamics use its Green's functions and asymptotics. Proposal: C3 [C2, F10]. F10 and C3 are both graduate, so the level rule holds.
3. **F8 opens nothing.** H6 Experimental Particle Physics and A4 Observational Astronomy are experimental volumes that need instrumentation more than data analysis alone. Proposal: H6 [H1, F8] in place of [H1, F6], and A4 [A1, E3, F8] in place of [A1, E3, F6]. F6 stays in the closure through F8, so no prerequisite is lost.
4. **F12 prerequisite.** F12 Machine Learning for Physics needs data analysis (F6) but only a little of the large-scale computing of F11. Proposal: F12 [F6], with F11 recommended. This lets a reader reach machine learning earlier. T11 keeps [T7, F12].
5. **F1 opens nothing directly.** Proposal (made also in M-mechanics.md): M5 [M3, F1], because fluid mechanics uses dimensional analysis in every chapter.
6. **Math 3.0 prerequisites.** F1 uses rank and null space for the pi theorem; proposal: F1 math3 [math3:A1]. F7, F8, F13, F14 and F15 have no Math 3.0 prerequisites, which is correct for their content.
