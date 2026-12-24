# cycle

The program works out the Otto, Diesel, Stirling and Carnot cycles of an ideal gas from the states at their corners. It is the simulation `cycle` of T1, Chapters 6, 7 and 9 (docs/plan/volumes/T1.md).

Between two corners the gas goes along an isochore, an isobar, an isotherm or an adiabat. The work, the heat and the change of the entropy of each step follow from its two ends in closed form. The signs are those of the book: Q is the heat that the gas takes in and W the work done on it, so dU = Q + W. The ratio of the heat capacities is fixed, so the cycles leave out the burnt gas, the valves, friction and the heat lost to the walls. A real engine has about half the efficiency of its ideal cycle.

A cycle can run backward too, as a fridge or a heat pump. `Reversed` in the package `model/` gives it.

## Run

```sh
cd sims
go run ./T1/cycle -out T1/cycle/out
go run ./T1/cycle -r 12 -t3 2700 -gamma 1.35
```

Flags: `-gamma` (1.4), `-r` and `-t3` (the compression ratio, 10, and the highest temperature, 2500 K, of the Otto cycle), `-rd` and `-rho` (the compression ratio, 18, and the cutoff ratio, 2, of the Diesel cycle) and `-out` (the output folder). The gas, the Stirling engine and the Carnot cycle are those of Chapter 6.

## Output

- `corners.csv`: the pressure, the volume and the temperature at the start of each step, with the work and the heat of the step.
- `paths.csv`: points on the p-V and the T-S diagram of each cycle. The entropy is zero at the first corner.
- `efficiency.csv`: the efficiency of the Otto and the Diesel cycle against the compression ratio.
- `carnot.csv`: a Carnot cycle with its hot side at 293 K, forward and backward, against the temperature of its cold side: the efficiency and the coefficients of performance of a fridge and a heat pump.
- `summary.json`: for each cycle the work out, the heat in, the heat out, the efficiency and the Carnot limit of its extreme temperatures.

The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the first command above.

## Tests

- The first law holds in each step and round each cycle to 1e-12 of the heat taken in, and the entropy of the gas comes back to its start.
- The work of each step is the area under its path on the p-V diagram, and the heat the area under it on the T-S diagram, by Simpson's rule.
- The Carnot efficiency is 1 - Tc/Th to 1e-12 for any size and any gas, and so is that of the Stirling cycle with a perfect regenerator.
- The Otto and Diesel cycles agree with their formulas and stay below the Carnot limit.
- The numbers of Chapter 6 come back: 60.2 percent for the Otto cycle, 63.2 for the Diesel cycle and 0.93 for the toy Stirling engine with no regenerator.
- The command writes the files and refuses corners that no cycle can have.
