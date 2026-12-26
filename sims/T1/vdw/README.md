# vdw

The isotherms of the van der Waals gas, the Maxwell construction and the curve of coexistence. It is the simulation `vdw` of T1, Chapter 13 (docs/plan/volumes/T1.md).

The constants a and b come from the measured critical temperature and pressure of the gas, in `data/T1/nist-webbook-real-gases`. Below the critical temperature an isotherm has a loop. The program finds the level line that cuts off two equal areas by halving the range of pressures, and the two volumes at its ends in the same way. All of this runs in reduced units, so one search serves every gas.

The van der Waals gas is a model with two constants, and both are used up by the critical temperature and pressure. So its other numbers are predictions, and some are poor: the critical volume of carbon dioxide comes out at 128.5 cm^3/mol, and the measured one is 94.1.

## Run

```sh
cd sims
go run ./T1/vdw -out T1/vdw/out
go run ./T1/vdw -gas N2 -t -170,-160,-150
```

Flags: `-gas` (the formula of the gas, CO2), `-t` (the temperatures in C, by default the five of Andrews), `-data` (the table of critical points) and `-out` (the output folder).

## Output

- `isotherms.csv`: the pressure against the molar volume at each temperature, from 1.3 b to 40 b: `p_MPa` with the loop and `p_level_MPa` with the level line in its place.
- `coexistence.csv`: the reduced pressure and the reduced volumes of the liquid and the gas, for reduced temperatures from 0.40 to 1.
- `summary.json`: a, b, the critical point and the level lines.

The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the first command above.

## Tests

- A search for the critical point, with no use of its formulas, gives pc = a/(27 b^2), Vc = 3b and Tc = 8a/(27 R b) to 1e-9. There the isotherm is level and does not bend.
- The two areas of the construction are equal to 1e-8 of the area under the isotherm, by the formula and by Simpson's rule.
- The pressures and the volumes agree with the closed form of J. Lekner, Am. J. Phys. 50, 161 (1982).
- Near the critical point the difference of the two reduced densities goes as 4 (1 - T)^(1/2).
- Carbon dioxide at 280 K gives the numbers of fig:rgs-maxwell.
- The command writes the files and refuses an unknown gas and a temperature at which it cannot find two phases.
