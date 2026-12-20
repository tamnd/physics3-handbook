# join

Waves on a string made of pieces with different masses per length mu under one tension T. Each piece has the wave speed c = sqrt(T/mu) and the impedance Z = sqrt(T mu) = T/c. The program steps the wave equation by the leapfrog scheme with the Courant number 1 in each piece: the time step k is the same everywhere, and the cell of a piece is h = c k. Then a pulse moves one cell in each step with no error. A node at a join has half the mass of a cell on each side, and the update of the node follows from Newton's law for it. At a join this update splits a pulse into the reflected and the transmitted pulses of the exact solution, and a dashpot at an end (the force -b dy/dt) reflects (Z - b)/(Z + b) of the pulse. The program compares the waves with the formulas

R = (Z1 - Z2)/(Z1 + Z2), T = 2 Z1/(Z1 + Z2),

checks that the energy is kept, and finds the reflection of a tone from a layer between two strings. It is the simulation `join` of M2, Chapter 7.

The default strings are the worked example of the chapter: 1 g/m joined to 4 g/m, under a tension of 10 N. The wave speeds are 100 m/s and 50 m/s, and the impedances are Z1 = 0.1 kg/s and Z2 = 0.2 kg/s. The first string is 2 m long with 400 cells (h = 5 mm), so k = 50 microseconds. The second string has 400 cells of 2.5 mm, and its far end has a dashpot b = Z2, so nothing comes back from it. A Gaussian pulse e^{-(x - x0)^2/(2 sigma^2)} of height 1 and width sigma = 5 cm starts at the middle of the first string and moves to the join. The left end is fixed.

## Run

```sh
cd sims
go run ./M2/join -out M2/join/out
```

Flags: `-tension` (N, 10), `-mu1` and `-mu2` (the masses per length of the two strings, kg/m, 0.001 and 0.004), `-length` (the length of the first string, m, 2), `-n` (the cells of each string, a multiple of 4, 400), `-width` (the width of the pulse, m, 0.05), `-ratios` (the values of Z2/Z1 for the table, "0.1,0.2,0.5,1,2,5,10"), `-b` (the dashpots at the end, in units of Z1, "0,0.25,0.5,1,2,4,10"), `-mu3` (the mass per length of the string behind the layer, kg/m, 0.081), `-period` (the period of the tone, in time steps, a multiple of 4, 40) and `-out` (the output folder).

## Output

- `join.csv`: the two strings at t = 0, 5, 10, 15 and 20 ms, with the exact motion. The position x is measured from the join.
- `ratios.csv`: R and T, measured and exact, and the fractions of the energy in the reflected and the transmitted pulses, for each Z2/Z1, with the free end (Z2/Z1 = 0) and the fixed end (Z2/Z1 infinite). For the free end the column T is the height at the end.
- `dashpot.csv`: R for a first string that ends in a dashpot, and the fraction of the energy that the dashpot takes, measured and exact (1 - R^2), for each b/Z1.
- `layer.csv`: the size of the reflection of a tone of 500 Hz (40 steps) from a layer of impedance sqrt(Z1 Z3) between the first string and a string of 81 g/m (Z3 = 0.9 kg/s), for the layer thickness d from 0 to half a wavelength in the layer, with the exact value |(r12 + r23 e^{2 i delta})/(1 + r12 r23 e^{2 i delta})| for delta = 2 pi d/lambda2. The tone has a rise of 4 periods and a flat part of 24 periods, and the reflection is measured over 8 periods in the middle of the reflected tone.
- `summary.json`: all the numbers below.

The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the command above:

- At the join of 1 g/m and 4 g/m, the reflected pulse has the height -0.333333 and the transmitted pulse 0.666667, as R = -1/3 and T = 2/3. The reflected pulse is upside down, and the transmitted pulse is half as wide as the incident pulse, because it moves at half the speed. The motion agrees with the exact motion to 3e-15. The reflected pulse has 1/9 of the energy and the transmitted pulse 8/9 (0.111111 and 0.888889).
- Rows of `ratios.csv` (measured; they agree with the formulas to 8e-15):

  | Z2/Z1 | R | T | energy reflected | energy transmitted |
  | --- | --- | --- | --- | --- |
  | 0 (free end) | 1 | 2 (height at the end) | 1 | 0 |
  | 0.1 | 0.8182 | 1.8182 | 0.6694 | 0.3306 |
  | 0.5 | 0.3333 | 1.3333 | 0.1111 | 0.8889 |
  | 1 | 0 | 1 | 0 | 1 |
  | 2 | -0.3333 | 0.6667 | 0.1111 | 0.8889 |
  | 10 | -0.8182 | 0.1818 | 0.6694 | 0.3306 |
  | infinite (fixed end) | -1 | 0 | 1 | 0 |

  From a heavy string to a light one the transmitted pulse is higher than the incident pulse, up to twice as high. It carries less energy all the same, because the energy goes as Z times the height squared. The energies of the two pulses add up to the energy of the incident pulse to 1e-12. For Z2/Z1 = q and 1/q, R changes sign and the energy fractions are the same.
- A dashpot with b = Z1 at the end reflects 3e-16 of the pulse: the end looks like an infinite string, and the dashpot takes all the energy. For b = 0.25 Z1 and 4 Z1, R is 0.6 and -0.6, and the dashpot takes 0.64 of the energy. The results agree with (Z - b)/(Z + b) and 1 - R^2 to 7e-15.
- At 500 Hz the wavelength in the layer of 9 g/m is 66.7 mm. Without the layer the tone reflects 0.800000, as R = (0.1 - 0.9)/(0.1 + 0.9). A layer of a quarter wavelength (16.7 mm) reflects 4e-13. A layer of half a wavelength reflects 0.8 again, as if it were not there. The reflection agrees with the formula to 7e-9 for each thickness.
- In each run the energy of the scheme plus the energy taken by the dashpots stays constant to 7e-15.

## Tests

- On one string a pulse moves one cell in each step with no change to 1e-13, and the energy stays constant. The cell is c k and the impedance sqrt(T mu).
- At a join with Z2/Z1 = 0.3, 1, 2 and 7, the reflected and the transmitted pulses have the heights R and T to 1e-12, their energies are R^2 and (Z2/Z1) T^2 of the energy of the pulse to 1e-9, and the energy stays constant to 1e-12.
- At a free end the end rises to 2 and R = 1; at a fixed end R = -1. A dashpot b = 0.5, 1 and 3 Z reflects (Z - b)/(Z + b) and takes 1 - R^2 of the energy.
- The reflection of a tone from a layer agrees with the formula to 1e-5 for four thicknesses, and the formula gives no reflection for a quarter-wave layer of impedance sqrt(Z1 Z3).
- The projection gives the size of a sampled sine to 1e-14.
- The command writes the files, gives R = -1/3, T = 2/3 and the energies 1/9 and 8/9 for the default strings, and refuses too few cells, a bad period, Z2/Z1 = 0, a pulse narrower than two cells and a negative mass.
