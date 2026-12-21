# Simulations

The simulations of Physics 3.0 are Go programs in this module, `github.com/tamnd/physics3-handbook/sims` (docs/plan/42-figures-and-code.md and 45-architecture.md). Each one is in `sims/<code>/<name>/` and has:

- `main.go`, a command that writes the data for the figures of the PDF (CSV and JSON) into an output folder;
- the model and the integrator, in the same package, or in `sims/<code>/<name>/model/` when a moving figure of the site runs it (below);
- a test file that checks the program against a known result: a conserved quantity to a stated tolerance, an exact solution, or a published number;
- a short `README.md`: what the program models, how to run it, what it writes and what the tests check.

The code uses the standard library and, when a program needs it, gonum. Run the checks from the root of the handbook:

```sh
cd sims
gofmt -l .
go vet ./...
go test ./...
```

`scripts/ci.sh` runs the same steps. A chapter names a simulation in a `simulation` block with `sim=<name>` (docs/content-format.md), and `phb check` (K003) checks that `sims/<code>/<name>/` has `main.go`, a test and a `README.md`. A figure program reads the output with `ph.read_table(path)` of the physics kit of phb (docs/figures.md). Commit the output that a figure reads, and run the command again when the program changes, because the cache of the figures does not follow the data files.

| Simulation | Chapter | Method | Tests |
| --- | --- | --- | --- |
| `M1/trajectory` | M1, 2 and 4 | RK4 with no drag, linear drag and quadratic drag | the parabola to 1e-9 m inside the flight and the landing to 1e-6 m; the exact path with linear drag to 1e-10 m; the range, time, top, landing and best angle of a golf ball and a table tennis ball at 20 m/s and 45 degrees; a range that changes by 2e-7 m for half the step; the terminal speeds and fall times of coffee filters against vt tanh(g t/vt) |
| `M1/collide` | M1, 5 and 7 | exact collisions on a line and of smooth discs; event-driven discs in a box whose edges wrap around | momentum, restitution, the energy loss (1 - e^2) mu v_rel^2 / 2 and K = K_cm + K_rel to 1e-12; the right angle of equal masses; the angles in the centre-of-mass frame and in the lab; the largest angle asin(m2/m1); a gas of discs keeps its momentum to 1e-12, and its energy for e = 1; the worked examples of the chapter |
| `M1/integrate-accel` | M1, 1 | the trapezoid rule, twice | an offset gives offset t^2/2 exactly; the 30 m lift with an offset, with noise, with the offset from the rest and with the end correction; the error of a shake that falls as dt^2; the random walk of white noise against sigma sqrt(dt t^3/3) |
| `M1/orbit` | M1, 12 | velocity Verlet | energy and angular momentum to 1 part in 10^8 over 1000 orbits; Kepler's third law |
| `M1/precession` | M1, 12 | velocity Verlet | the exact orbit of the force -k/r^2 - c/r^3 to 1 part in 10^5; the turn of the perihelion, 2 pi (1/gamma - 1) in each orbit |
| `M1/hohmann` | M1, 12 | velocity Verlet | the burns and the time of the transfer from 300 km to the geostationary orbit by vis-viva; the flight reaches r_2 at the time pi sqrt(a^3/GM) to 1 part in 10^6 |
| `M1/foucault` | M1, 13 | RK4 | the exact solution of the pendulum in the turning frame; the plane of the swing turns at Omega sin(phi) in Paris, at the pole, at the equator and in the south; cusps at the turning points |
| `M1/slip-roll` | M1, 8 | exact steps of constant acceleration | the end of the slip, t* = v0 / (g (3.5 mu_k cos(theta) - sin(theta))), to 1 part in 10^9; rolling after t*; the energy lost over the sliding distance |
| `E1/laplace` | E1, 4 and 5 | SOR (red-black) on a square grid; method of moments | the exact potential of coaxial cylinders, error of order h^2; C d/(eps0 w) of two strips in free space by the grid and by the method of moments, within 0.5 per cent; Gauss's law for the charges |
| `M1/top` | M1, 9 | RK4 on the three Lagrange equations in the Euler angles | the energy, p_phi and p_psi constant to 1e-9; the lowest tilt, the period of the nodding and the mean precession rate against the exact integrals to 1e-7; the limits of a fast top; order 4 |
| `E1/fieldlines` | E1, 2 and 3 | RK4 along E/abs(E) from a circle round each charge; Gauss-Legendre quadrature for the flux | where the lines end (12 of the 24 lines of +2q end on -q); no crossings; the stream function constant along a line to 1e-6; out minus in for the four curves of fig:gau-lines-count; E = 0 at 3 + 2 sqrt 2; the V = 0 circle; the dipole ratios 1.020 and 0.985 at 5 d; the flux q through spheres, 1/6 through a face of a cube and 1/24 through a far face with the charge at a corner, to 1e-9 |
| `E1/rc` | E1, 6 | RK4 with the jumps of the source on the step ends | V0 (1 - e^{-t/RC}) and V0 e^{-t/RC} to 1e-11 V; the energy split, half of C V0^2 to the capacitor and half to the resistor, for any R; the steady state of a square wave; order 4 |
| `E1/cyclotron` | E1, 7 | Boris push | radius and period against the exact Boris values to round-off and against m v/(qB) and 2 pi m/(qB) to order h^2; constant speed; the E x B drift E/B, the straight path of the velocity selector and the height of the cycloid |
| `E1/biot-savart` | E1, 8 | the law of Biot and Savart summed over short pieces of the wire (midpoint rule) | the loop on the axis and against the complete elliptic integrals off the axis; the helix against the current sheet and a stack of loops; the Helmholtz field (4/5)^{3/2} mu0 I/R, zero curvature and the 1 per cent region |
| `E1/rlc` | E1, 11 | RK4; projection of the steady current on sin and cos | amplitude V0/abs(Z) and lag atan(X/R) to 1e-6 for Q = 2, 10 and 50; the half-power points and the width R/L; the capacitor voltage Q V0 at resonance; the free decay |
| `E1/rails` | E1, 10 | RK4 on the speed of the rod with the heat, the work, the energy from the battery and the charge | the exact v = v_t + (v0 - v_t) e^{-t/tau} and the heat; the energy balance K + heat = K0 + work + battery at each step; the wrong sign makes the imbalance twice the heat; B L q = m v; heat/battery tends to 1/2; the order of RK4 and of Euler's method |
| `E1/maxwell1d` | E1, 13 | the method of Yee (leapfrog of Ex and By on a staggered grid), with the ends of Mur | the speed 1/sqrt(eps mu) of a pulse in five media; at a slab with eps = 4 eps0, r = -1/3, t = 2/3, half the width, the energy split 1/9 and 8/9 and the speed c/2; r and t for mu and for eps mu = 4; the energy of Yee's method constant to 1e-14; the speed against the dispersion relation of the grid; the growth above c0 dt = dz against its formula |
| `M2/damped` | M2, 2 | RK4, with the step cut at each turning point | the exact motion in the three regimes to 1e-9; the log decrement, pi/delta = sqrt(Q^2 - 1/4) and the period 2 pi/omega_d to 1e-8; E + W = E0; the time to settle at critical damping; dry friction turning points (-1)^n (x0 - 2 n a); the 4c/3 slope of 1/abs(x_n) for quadratic drag |
| `M2/driven` | M2, 3 | RK4; the steady motion by projection on cos and sin | the steady amplitude, lag and power against the exact formulas; the peak at sqrt(omega0^2 - gamma^2/2); the half-power width omega0/Q; the lags 45, 90 and 135 degrees; the build-up to 1 - 1/e at 2Q/omega0; the beat period 2 pi/abs(omega - omega_d); transmission 1 at sqrt(2) omega0 |
| `M2/chain` | M2, 4, 5, 6, 10 | cyclic Jacobi rotations of the dynamical matrix; velocity Verlet | omega_n = 2 sqrt(k/m) sin(n pi/(2(N+1))) and the sine shapes to 1e-12; two coupled masses; the two branches and the gap of the diatomic ring; the mode energies add up to the energy; Verlet against the sum of the modes; the decay e^{-mu j} above the cut-off |
| `M2/string` | M2, 6, 8 | the leapfrog scheme with fixed and free ends | d'Alembert's solution to 1e-13 at r = 1 and the h^2 error at r = 0.5; the energy kept to 1e-12 for r <= 1; the growth of the highest mode for r > 1; the reflections at a free and a fixed end; the Fourier coefficients and the mode energies of a pluck |
| `M2/join` | M2, 7 | the leapfrog scheme with the Courant number 1 in each piece, so a pulse moves one cell in each step | R = (Z1 - Z2)/(Z1 + Z2) and T = 2 Z1/(Z1 + Z2) to 1e-12; the energies R^2 and (Z2/Z1) T^2; the free and the fixed end; a dashpot reflects (Z - b)/(Z + b) and takes 1 - R^2; the reflection from a layer against the formula, none at a quarter wavelength |
| `M2/series` | M2, 8 | partial sums of Fourier sine series on a grid of 2001 points | the coefficients of the square wave, the pluck and the strike against numerical integrals; the Gibbs overshoot 0.0894899 at x = 1/(n + 1); the rates n^{-1/2} (rms) and 1/n; Parseval's identity; the mode energies of a pluck and a strike |
| `M2/fourier` | M2, 9 | the DFT by the direct sum and a radix-2 FFT, with no window or the Hann window; the hourly tide at Boston from `data/M1/boston-tide-2025` | the FFT against the direct sum, the inverse and Parseval's identity; one peak for a tone on a bin; the leakage between bins with and without the window; aliasing; burst length times width 1; the decay width gamma/pi; the tidal lines O1, K1 and M2 |
| `M2/packet` | M2, 10 | radix-2 FFT; each Fourier component turned by omega(k) t, with no time step | the FFT against the direct sum; the centre t <v_g> and the width sqrt(width0^2 + t^2 Var(v_g)) to 1e-8; the Gaussian formula for a quadratic omega(k); the peak at v_g(k0) and a crest at the phase velocity |
| `M2/doppler` | M2, 11 | the arrival of each crest by bisection, in the frame of the air; the heard frequency is one over the time between two crests | f (v + v_obs)/(v - v_src) to 1e-12 on a line; the car 438.3, 367.8 and 435.0 Hz; no shift from a wind; f v/(v - u cos(theta)) to 1e-5 and a fall of 2d/u for a car that passes; the Mach angle asin(v/u) to 1e-6; the analysis table of the phone on a cord |
| `A1/skychart` | A1, 1, 2, 3 and 7 | one rotation from the equator to the horizon by the sidereal time and the latitude; the Sun and the planets from the elements of JPL by Kepler's equation, the Moon from the series of the Astronomical Almanac, the bright stars with precession; sunrise, noon and sunset by iteration | the altitude of the pole equals the latitude to 1e-9 degree; the sidereal time of Meeus; sunrise, noon and sunset of three places on four dates within 1 minute of the NOAA solar calculator; the Sun, the Moon and five planets against JPL Horizons, the Sun within 0.01 degree; the precession of Meeus, Example 21.b; the equation of time of 2027 |
| `F3/taylor` | F3, 2 | partial sums by the recurrence of the terms; the AGM, the midpoint rule and RK4 for the period of a pendulum | each error below the bound of Lagrange for sin, cos, e^x, (1 + x)^p and ln(1 + x); the numbers of the chapter; the AGM, the midpoint rule with 8 points and RK4 agree to 1e-9; the series in sin(theta0/2) tends to the AGM; the limits 7.2, 22.8, 42, 74, 73 and 106 degrees of T = T0 and the two corrections |

## WebAssembly

A moving figure of the site can run a simulation in the page (docs/plan/52-webassembly.md). The model of that simulation is a package of its own, `sims/<code>/<name>/model/`, with the tests of the model, and `main.go` is a thin command over it. `sims/web/<code>/` is the bundle of a volume: a command for GOOS=js GOARCH=wasm that puts one object for each simulation on `globalThis.phbSim`, with no fmt and no encoding/json. Its test builds the bundle as the site builds it, runs it in Node and checks each function against the model run natively, to 1e-12; the test is skipped with no `node` on PATH. The bundles are build output: phb builds them for the site, and git does not keep `*.wasm`.

| Bundle | Simulations | Functions | Moving figures |
| --- | --- | --- | --- |
| `web/M1` | `M1/orbit` | `phbSim.orbit.period`, `track` and `drift` | `interactive/orbit-launch` (fig:launch-family) |
| `web/A1` | `A1/skychart` | `phbSim.skychart.jd`, `lst`, `sky`, `stars` and `sun` | `interactive/sky-tonight` (fig:sky-map-south) |
| `web/F3` | `F3/taylor` | `phbSim.taylor.sum`, `poly`, `sums`, `bound`, `reach`, `period`, `midpoint`, `series`, `swing` and `agm` | `interactive/taylor-terms` (fig:ser-sin-taylor), `interactive/small-angle` (fig:ser-swing-apart) |

A moving figure names its bundle with `sim: <code>` in its `figure.yaml`, and `phb check` runs the checks of the figure on the bundle in Node (docs/figures.md of physics3-agent).
