# clapeyron

The vapour pressure of water from the Clausius-Clapeyron equation, dp/dT = L/(T dv). It is the simulation `clapeyron` of T1, Chapter 12 (docs/plan/volumes/T1.md).

The program starts at the normal boiling point, 373.124 K and 101.325 kPa, and integrates the equation down to 1 C and up to 150 C by RK4 on ln p. It does so three times. The first curve has a fixed latent heat, and the second one a latent heat that falls along a line. Both take the vapour as an ideal gas and drop the volume of the liquid. The third curve has no such model: it reads the latent heats and the volumes from the table of NIST in `data/T1/nist-webbook-fluids`.

The NIST tables come from one equation of state, which obeys the Clausius-Clapeyron equation by its construction. So the third curve tests the program and the table, and not water.

## Run

```sh
cd sims
go run ./T1/clapeyron -out T1/clapeyron/out
go run ./T1/clapeyron -slope -2400
```

Flags: `-slope` (the slope of the latent heat, -2650 J/(kg K), the value of Chapter 12), `-data` (the table) and `-out` (the output folder).

## Output

- `curve.csv`: the measured pressure and the three curves at each temperature of the table up to 150 C.
- `boiling.csv`: the boiling point against the pressure from 20 to 200 kPa, from the second curve.
- `summary.json`: the largest errors of the three curves from 1 C to the boiling point, their errors at 20 C, and the boiling point at 70 kPa.

The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the first command above.

## Tests

- The integration agrees with the closed forms of the first two curves to 1e-9, up and down, and RK4 has the order 4.
- With the falling latent heat, the pressure agrees with NIST within 2 percent from 1 C to the boiling point. With a fixed one it is 21.4 percent too high at 20 C, as Chapter 12 says.
- With the measured heats and volumes the curve agrees within 0.3 percent. The five digits of the table leave an error of about 1 Pa, which counts most at 1 C, where the pressure is 657 Pa. Also the slopes agree with the differences between the rows within 0.4 percent up to 200 C.
- Water boils at 71.51 C at 33.7 kPa, the number of ex:phs-everest.
- The command writes the files and refuses a table with other columns.
