---
title: How to use this book
---

Water flows round the corner of a wall. A hair in a laser beam throws a row of bright and dark spots on a wall. A rod heated at one end warms along its length, slowly and then more slowly. A drum rings with tones that are not the harmonics of a string. A compass needle points along a field that a set of published numbers gives at every place on the Earth. Each of these is a problem that you can measure at home or with public data, and each one needs a method beyond the vectors, the series and the eigenvalues of F3 Mathematical Methods for Physics I: a function of a complex variable, a transform, a partial differential equation, a special function. This book teaches those methods as a physicist uses them. Each method starts from a physics problem, comes with a picture, and ends with a number that you can check. @fig:f4-chapter-graph shows the four parts of the book and how they depend on each other.

::: figure fig:f4-chapter-graph {fig=f4-front-chapter-graph width=1 alt="Four rounded boxes, one for each part of the book, with the numbers and titles of its chapters. On the left, one above the other, are Part I Complex methods, with Chapters 1 and 2, and Part II Transforms, with Chapters 3 to 5. On the right, one above the other, are Part III Partial differential equations, with Chapters 6 to 11, and Part IV Tensors and variations, with Chapters 12 and 13. Arrows go from Part I to Part II, from Part I to Part III and from Part II to Part III. No arrow goes into Part IV."}
The thirteen chapters of this book in four parts. An arrow from one part to another says that a chapter of the second part uses a chapter of the first. Part IV uses only F3, so you can read it at any time.
:::

## Why read it

F3 gave you the methods of the first year: you can add vectors, expand in a small parameter, integrate over a volume, take the divergence and the curl, find the modes of a matrix and solve the linear equations of a circuit. The second year asks for more. A field in a plane is the real part of a function of $z = x + iy$, and the function finds the field near an edge with a line of algebra. A pulse is a sum of frequencies, and its transform says how wide its spectrum is. A field that fills space obeys a partial differential equation, and separation of variables turns that equation into ordinary ones whose solutions have names: Legendre polynomials, spherical harmonics, Bessel functions. A point charge or a sudden blow is a delta, and the response to it, the Green's function, gives the response to every source. A body has an inertia tensor with three principal axes, and a light ray takes the path of least time. These methods are the language of M3 Analytical Mechanics, E4 Electrodynamics and Q3 Advanced Quantum Mechanics, and this book teaches them before those books need them.

When you finish the book, you can:

- find two-dimensional potentials and flows from analytic functions, and carry a solved problem to a new shape with a conformal map;
- compute real integrals of physics by residues, and read causality in the poles of a response function;
- compute and read the Fourier transforms of pulses, spectral lines and apertures, and use the width rule $\Delta t\,\Delta\omega \ge 1/2$;
- use the Dirac delta for point sources and impulses, and write the response of a linear system as a convolution with its impulse response;
- solve the linear equations of circuits and oscillators with the Laplace transform, and read stability from the poles of a transfer function;
- set up the heat, wave, Laplace and Poisson equations with their boundary conditions, and solve them by separation of variables in Cartesian, spherical and cylindrical coordinates;
- expand a function in the eigenfunctions of a Sturm-Liouville problem, and use Legendre polynomials, spherical harmonics and Bessel functions on physical problems;
- build and use the Green's functions of a string, an oscillator, the Poisson equation and the heat equation;
- write and transform Cartesian tensors, and find the principal axes of an inertia tensor;
- find the stationary paths of a functional, with and without a constraint.

## Who this book is for

The book is for students in the second year of university who study physics or engineering, and for adults who learn on their own and have finished F3. You need the whole of F3: complex numbers and the turning arrow of an oscillation, Taylor series, multiple integrals in polar, cylindrical and spherical coordinates, the gradient, the divergence, the curl and the Laplacian, the theorems of Gauss and Stokes, matrices and eigenvalues, the linear equations of first and second order, and Fourier series. Most readers take this book in the same year as M3 Analytical Mechanics, E3 Optics, Q2 Quantum Mechanics and T1 Thermal Physics. @tbl:f4-users shows which chapters the next books use first.

| Book | What it uses first | Chapters of this book |
| --- | --- | --- |
| M3 Analytical Mechanics | Hamilton's principle, the inertia tensor, normal modes | 13, 12, 8 |
| E4 Electrodynamics | boundary value problems, multipoles, waveguides, retarded potentials, the stress tensor | 6, 7, 9, 10, 11, 12, 4 |
| Q2 Quantum Mechanics | wave packets, momentum space, the oscillator, the hydrogen atom | 3, 4, 8, 9 |
| Q3 Advanced Quantum Mechanics | the propagator and scattering | 2, 3, 4, 11 |
| F9 and F10 | tensors; Green's functions and contour integrals | 12; 2, 11 |

: The chapters of this book that later books use first. {#tbl:f4-users}

Take the test @sec:f4-are-you-ready first. It takes about 45 minutes. Each answer names the chapter of F3 that teaches the skill, so a wrong answer tells you what to read before you start.

## This book and Math 3.0

Math 3.0 is the series of mathematics books that goes with this series. Its books prove the theorems that this book uses: N2 Multivariable Calculus, N5 Complex Analysis, N8 Fourier Analysis, N9 Partial Differential Equations, N12 Spectral Theory and N23 Special Functions, Asymptotics and Approximation. The two series share the work as in F3.

- This book states each result, shows why it is true with a picture or a short argument, and uses it on physics. The full proof stays in Math 3.0, and the text names the book, as "the proof is in math3:N5".
- Each method gets a check with numbers. A worked example, a figure or a lab checks the method on a case with a known answer.
- A word of mathematics, such as analytic function, residue, Fourier transform, Bessel function or tensor, has its definition in Math 3.0. This book names the book at the first use. The words in bold are the ideas of physics that come with the methods, such as the complex potential, the stream function, the response function, the impulse response and the principal axes.

You can read this book without Math 3.0. When a proof interests you, or when a step is not clear, follow the link.

## How a chapter goes

Each chapter has the parts of F3: a large figure and a question, goals, "Are you ready?" with a few questions on what the chapter uses, "Predict", the sections with worked examples and "Check yourself" questions, a lab, misconceptions, a summary with a table of the new symbols, problems on a ladder of one, two and three stars, and notes with the history and the sources. The solutions of the problems and the hints for the three-star problems are at the end of the chapter.

Some figures have a moving form on the website of the book. There you can drag a point and watch its image under a complex map, move two line charges and see the field lines and the equipotentials stay at right angles, set a flow past a cylinder with sliders, slide a pulse shorter and see its spectrum grow wider, and start a drum in one of its modes. The printed book shows one state of each moving figure.

## The labs and the kit

The labs use the phone and the kit of F3, a few new items and things from the kitchen. The phone runs the free app phyphox, which records sound and shows its spectrum, reads the magnetometer and times a sound. @tbl:f4-kit lists the items; the ones marked F3 come from the kit of that book.

| Item | Chapters | Price in US dollars, 2026 |
| --- | --- | --- |
| A phone with phyphox (F3) | 4, 8, 9, 10, 12, 13 | the phone of the reader |
| A multimeter, a 9 V battery with a clip, wires, crocodile clips and resistors (F3) | 1, 5 | 15 |
| A soft pencil (6B to 8B), paper, kitchen foil, a ruler and squared paper | 1 | 3 |
| An Arduino-compatible board with a cable, a capacitor and an inductor (F3) | 5, 7 | 15 |
| Four DS18B20 temperature sensors with a 4.7 kΩ resistor, a metal rod of 30 to 50 cm, foam pipe insulation and a mug | 7 | 12 |
| A red laser pointer of class 2, a hair or a thin wire, tape and a tape measure | 3 | 6 |
| A wine glass or a mug and a pencil | 4 | 0 |
| Food colouring, a tall clear glass and gelatine powder | 6 | 4 |
| A light chain of 0.5 to 1 m and a hook | 8 | 4 |
| A frame drum, a tom, or a balloon stretched over a tin can | 10 | 10 |
| A hat elastic or a long rubber band, small bags of coins, two nails or clamps | 11 | 2 |
| Thread, tape and a book | 12 | 1 |
| A tube of foam pipe insulation for 22 mm pipes, two sheets of stiff cardboard, a craft knife and two equal marbles | 13 | 4 |

: The kit of the book. The new items cost about 46 US dollars in 2026; the items of F3 cost about 30. {#tbl:f4-kit}

Three labs are data labs with published data: the refractive index of water in Chapter 2, the signal of a gravitational wave in Chapter 3 and the temperature of the soil in Chapter 6. Chapter 9 uses the published coefficients of the magnetic field of the Earth.

The labs use no mains electricity and no voltage above 9 V. These rules hold in every lab:

- Use batteries and the USB port of a laptop only. Do not short a battery, and put a resistor of at least 100 Ω in each branch of a circuit.
- The laser pointer of Chapter 3 is red and of class 2, below 1 mW. Never look into the beam or point it at a person, an animal, a mirror or the sky. Point it at a matte wall, and do not use a green or a "high power" pointer.
- Hot water scalds. Fill a mug below 80 °C, set it on a stable table and keep the cables away from its edge.
- A swinging chain, a phone on threads and a marble on a track move. Do these labs in a clear space, and keep marbles and bags of coins away from small children, who can swallow them.
- Tap a glass softly with a pencil; a glass with a crack can break.
- Food colouring stains clothes and tables.

## Numbers, units and conventions

The book uses SI units, and its constants come from the CODATA 2022 adjustment [@mohr2025]. The worked examples keep two or three significant figures, and the labs give each result with its uncertainty, with the fits and the rules of F2 Measurement and Uncertainty.

The book keeps the notation of F3: bold upright vectors, sans-serif matrices, the spherical coordinates $(r, \theta, \varphi)$ and the cylindrical coordinates $(s, \varphi, z)$, and $i$ for $\sqrt{-1}$. It adds these conventions.

- A complex variable is $z = x + iy$. In Part I, $z$ is not the third coordinate. The complex potential of a field or a flow is $\Phi = \phi + i\psi$, where $\phi$ is the potential and $\psi$ the stream function.
- An oscillation is $\operatorname{Re}\left(\tilde{x}\,e^{i\omega t}\right)$, as in F3. The Fourier transform keeps the same sign: $\tilde{f}(\omega) = \int f(t)\,e^{-i\omega t}\,\mathrm{d}t$. Quantum mechanics writes $e^{-i\omega t}$ for the time, and Chapter 3 shows how to read one convention in the other.
- The Laplace transform is $F(s) = \int_0^\infty f(t)\,e^{-st}\,\mathrm{d}t$.
- Spherical harmonics carry the phase of Condon and Shortley. Chapter 9 names the different normalization of geomagnetism where it uses it.
- From Chapter 12 on, a repeated index is summed from 1 to 3.

The table of symbols at the end of each chapter lists the symbols that the chapter brings in, and the notation table at the back lists them all.

## The four parts

Part I, Chapters 1 and 2, is complex methods. A function of a complex variable maps the plane, its real and imaginary parts give the potential and the field lines of a two-dimensional field, and a map carries a solved field to a new shape. Integrals round closed paths then compute real integrals and show that a cause comes before its effect. Part II, Chapters 3 to 5, is transforms: the Fourier transform of pulses and apertures, the Dirac delta of point sources and impulses, and the Laplace transform of circuits that switch on. Part III, Chapters 6 to 11, is partial differential equations. It sets up the heat, wave and Laplace equations, solves them by separation of variables, collects the solutions into Sturm-Liouville problems, meets the Legendre polynomials and the Bessel functions of the sphere and the cylinder, and ends with Green's functions. Part IV, Chapters 12 and 13, is tensors and the calculus of variations, which M3 Analytical Mechanics needs early.

The milestone of the book has four parts, each a test of a method. In the lab of Chapter 7 four sensors on a heated rod follow the decay of its modes. In Chapter 9 the potential near a charged sphere in a uniform field comes out as a short sum of Legendre polynomials, and you check the sum against the exact field; you also build the magnetic field of the Earth at your home from its published coefficients and compare it with the reading of your phone. In the lab of Chapter 10 the tones of a drum fall at the zeros of Bessel functions.

## Ideas shared with other books

Each idea of the series has one home, and other books use it by reference. The physics in the examples of this book has its home in other books: ideal flow in M5 Fluid Mechanics, electrostatics and capacitance in E1 Electricity and Magnetism and E4, the oscillator and the wave equation in M2 Oscillations and Waves, heat conduction in T1, diffraction in E3 Optics, and the field of the Earth in B4 Geophysics. This book states in one or two sentences what each example needs, so you do not need those books first. The proofs have their home in Math 3.0. This book is the home of the ideas of physics that come with the methods: the complex potential, the stream function, the field at an edge, the response function and its causality, the spectrum of a pulse and the time-bandwidth product, the impulse response, the transfer function, the square-root spreading of heat, the decay rate of a mode, the multipole expansion, the membrane mode, the response to a point load, the principal axes and the stationary path.

## Reading paths

You can read the book in order. Part IV needs only F3, so you can read it first if M3 Analytical Mechanics needs it. Three shorter paths:

- With M3 Analytical Mechanics: Chapters 13, 12 and 8. They cover the calculus of variations, the inertia tensor and the modes of a continuous system.
- With E4 Electrodynamics: Chapters 1, 4, 6, 7, 9, 10, 11 and 12. They cover potentials in two dimensions, point sources, the Laplace equation by separation, multipoles, cylinders, Green's functions and the stress tensor.
- With Q2 and Q3: Chapters 2, 3, 4, 8, 9 and 11. They cover contour integrals, wave packets, the delta, the oscillator and hydrogen functions, and propagators.
