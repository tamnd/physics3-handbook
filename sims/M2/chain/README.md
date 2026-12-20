# chain

A line of N beads of mass m joined by springs of constant k, with spacing a. The program finds the normal modes as the eigenvalues and the eigenvectors of the dynamical matrix M^{-1/2} K M^{-1/2} (K is the stiffness matrix), by cyclic Jacobi rotations in plain Go. It compares them with the exact modes of the uniform chain with fixed ends: omega_n = 2 sqrt(k/m) sin(n pi/(2(N+1))), with bead j moving as sin(j n pi/(N+1)). It also moves the chain, both as the sum of its modes and step by step by velocity Verlet. It is the simulation `chain` of M2: the coupled oscillators of Chapters 4 and 5, the limit N to infinity of Chapter 6, and the dispersion relation of the lattice and its cut-off in Chapter 10.

The default units are m = k = a = 1. Then sqrt(k/m) = 1 rad/s, the cut-off 2 sqrt(k/m) is 2 rad/s, and the long-wave speed c = a sqrt(k/m) is 1 bead spacing per second. The program can also take beads of different masses and springs of different constants, a ring in the place of fixed ends, and a diatomic chain (alternate masses m and m2).

## Run

```sh
cd sims
go run ./M2/chain -out M2/chain/out
```

Flags: `-m`, `-k` and `-a` (the mass, the spring constant and the spacing, 1), `-n` (the beads of the chain whose mode shapes are written, 5), `-spectra` (the chains checked against the sine formula, 2,5,10,50,100), `-ratio` (m2/m of the diatomic chain, 2), `-pluck-n` and `-pluck-at` (the plucked chain and the plucked bead, 20 and 5), `-drive` (the drive angular frequencies of the long chain, in units of sqrt(k/m), 1,1.8,2.5) and `-out` (the output folder).

## Output

- `modes.csv`: the five modes of a chain of 5 beads. For each mode it gives omega with the exact value, and the shape at the beads 0 to 6 (the two ends are fixed), scaled to compare with sin(j n pi/6).
- `spectrum.csv`: omega_n of the chains of 2, 5, 10, 50 and 100 beads against the formula, with q a = n pi/(N+1).
- `limit.csv`: omega_1 and omega_3 over the string values c n pi/L, with L = (N+1) a, for N from 3 to 200, and the series 1 - (pi/(N+1))^2/24.
- `dispersion.csv`: for q a from 0 to pi, the lattice omega = 2 sqrt(k/m) |sin(q a/2)|, the string line c q, the phase velocity omega/q and the group velocity a sqrt(k/m) cos(q a/2). It also gives the two branches of the diatomic chain (cell length 2a, masses m and 2m): omega^2 = k (1/m + 1/m2) -+ k sqrt((1/m + 1/m2)^2 - 4 sin^2(q a)/(m m2)).
- `pluck_modes.csv`: the energy of each mode of a chain of 20 beads with bead 5 pulled aside by 1 and released (the other beads on straight lines to the ends).
- `pluck.csv`: that chain at 17 times over one period of the lowest mode, by the modes and by Verlet.
- `drive.csv`: a chain of 400 beads with its left end moved as sin(omega t), switched on smoothly over 20 periods. It gives the steady amplitude of the beads 1 to 40 at t = 300 s, with the exact value. The exact value is 1 below the cut-off (a travelling wave), and e^{-mu j} above it, with cosh(mu) = m omega^2/(2k) - 1.
- `summary.json`: all the numbers below.

The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the command above:

- The computed omega_n agree with the sine formula to 3e-14 sqrt(k/m) for N up to 100, and the shapes agree with sin(j n pi/(N+1)) to 3e-12. For N = 5 the modes are 0.517638, 1.000000, 1.414214, 1.732051 and 1.931852 rad/s. For N = 100, omega_1 = 0.031104 and omega_100 = 1.999758, close to the cut-off 2.
- The limit of the string: omega_1/(c pi/L) is 0.97450 for N = 3, 0.99660 for N = 10 and 0.99984 for N = 50. omega_3/(3 c pi/L) is 0.78421, 0.96969 and 0.99858. Each follows 1 - (n pi/(N+1))^2/24 for large N, so the chain is a string for the modes whose wavelength is many spacings long.
- The lattice: the phase velocity at the edge of the zone, q a = pi, is 2c/pi = 0.63662 c, and the group velocity there is 0. No wave of higher frequency moves along the chain.
- The diatomic ring of 20 cells with m2 = 2m: its 40 modes lie on the two branches to 3e-14 (in omega^2). The gap goes from sqrt(2k/m2) = 1 to sqrt(2k/m) = 1.414214 rad/s and has no mode in it, and the top of the optical branch is sqrt(2k (1/m + 1/m2)) = 1.732051 rad/s.
- The pluck of bead 5 of 20: mode 1 holds 51.8 per cent of the energy and mode 2 28.0 per cent. Modes 1, 2, 3 and 6 hold 90 per cent, but 14 modes are needed for 99 per cent: the kink at the plucked bead is made of many modes. The mode energies add up to the energy at the start to 2e-15. Verlet with steps of 1 ms agrees with the sum of the modes to 2e-7 over a period of mode 1 (42 s), and keeps the energy to 5e-8.
- The driven chain: at 1 rad/s the amplitude is 1.000000 out to bead 40 (error 2e-7), and the front reaches bead 50 at 0.835 spacings per second, near the group velocity 0.866. At 1.8 rad/s the amplitude is 1 to 1.6e-3, and the front moves at 0.433, against the group velocity 0.436. At 2.5 rad/s, above the cut-off, the amplitude falls by e^{-mu} = 0.25 from each bead to the next (mu = ln 4 = 1.3863; from the computed amplitudes 1.3862). The beads move in opposite phase, and no front reaches bead 50.

## Tests

- The Jacobi rotations give A v = lambda v and orthonormal vectors to 1e-12 for a random symmetric matrix.
- The uniform chain with N = 1, 2, 5 and 30: omega_n to 1e-12 and the shapes to 1e-10.
- Two masses with a weak coupling spring: sqrt(k/m) in phase and sqrt((k + 2 k_c)/m) in opposite phase.
- The diatomic ring: the modes on the two branches to 1e-12 in omega^2, no mode in the gap, and the edges of the gap at the edge of the zone.
- A chain with one heavy bead from a random start: the mode energies add up to the energy, and Verlet agrees with the sum of the modes to 1e-5 over 20 s.
- The decay above the cut-off solves the equation of the chain, it is 0 below the cut-off, and the group velocity is the derivative of the lattice omega(q).
- The command writes the files and refuses a mass ratio of 1, a plucked bead outside the chain, an empty chain and a negative frequency.
