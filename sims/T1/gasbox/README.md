# gasbox

Hard discs fly about in a square box and hit each other and the walls. The program measures the pressure on the walls and the distribution of the speeds. It is the simulation `gasbox` of T1, Chapters 2 and 14 (docs/plan/volumes/T1.md).

The method is event-driven molecular dynamics. Between two hits all discs run along straight lines, so the program works out the time of the next hit and goes there at once. There is no time step and no error from one. The hits are elastic and the discs are smooth, so they do not turn. The mass of a disc, the side of the box and the mean energy of a disc are all 1. A gas in a plane has the mean energy kT for each molecule, so kT = 1 as well.

All discs start with the same speed, in directions picked by lot. After two or three hits for each disc the speeds have the two-dimensional Maxwell-Boltzmann distribution, (v/kT) e^(-v^2/2kT).

## The pressure

A disc covers some of the area, so the pressure is above that of the ideal gas. For a wide gas that covers the fraction phi, pA/(NkT) is close to (1 + phi^2/8)/(1 - phi)^2, the formula of D. Henderson, Mol. Phys. 30, 971 (1975). At phi = 0.01 this is 2.0 percent above the ideal gas already. So the test of the ideal-gas law within 2 percent runs at phi = 0.0025, and the boxes with more discs are tested against Henderson's formula.

A is the area that the centres of the discs can reach. In a small box that is crowded the pressure is below the formula: discs gather at the walls, which leaves the middle thinner. The gap is about 7 percent for 50 discs at phi = 0.2, and halves for four times the discs.

## Run

```sh
cd sims
go run ./T1/gasbox -out T1/gasbox/out
go run ./T1/gasbox -n 100 -time 20
```

Flags: `-n` (the number of discs, 400), `-time` (the time of each run, 60), `-seed` (the seed of the directions, 7) and `-out` (the output folder).

A gas of discs is chaotic: a change in the last digit grows until every path is different. So two kinds of processor can give different paths from the same seed, and different last digits in the output. The averages agree within their uncertainties.

## Output

- `pressure.csv`: pA/(NkT) against phi with its standard uncertainty, from the spread of ten parts of the run, and Henderson's formula.
- `speeds.csv`: the histogram of 50 pictures of the speeds, with the law.
- `spread.csv`: <v^4>/<v^2>^2 against the time, from 1 at the start to 2, and the hits that each disc has had.
- `box.csv`: the places and the velocities of the discs at the time 2.
- `summary.json`: the parameters, the pressures and the chi-square test of the speeds.

The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the first command above.

## Tests

- One disc pushes the walls as a calculation by hand says, and two discs head on trade their velocities.
- The energy stays the same to 1e-11, no disc leaves the box and no two discs overlap.
- With all velocities turned round, the gas goes back to its start.
- The pressure agrees with the ideal-gas law within 2 percent at phi = 0.0025, and with Henderson's formula within 1 percent at 0.01 and within 2 percent up to 0.1. The gap from the walls is twice as large for a quarter of the discs.
- 20000 speeds pass the chi-square test of the law at the 1 percent level. The speeds at the start and speeds from the law for space fail it.
- The command writes the files and refuses numbers that no box can have.
