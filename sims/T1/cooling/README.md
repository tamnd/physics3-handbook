# cooling

A cup of hot water cools in a room. The program fits two models to a logged curve: Newton's law of cooling, and a law with evaporation from the open surface. It is the simulation `cooling` of T1, Chapters 1 and 5 (docs/plan/volumes/T1.md).

Newton's law has the solution T(t) = Ta + (T0 - Ta) e^(-t/tau) with tau = C/hA. The second model has no closed form, so RK4 integrates it: the cup loses hA (T - Ta) to the air and k (pw(T) - RH pw(Ta)) by evaporation, where pw is the vapour pressure of water. The model can take radiation too, but a fit cannot tell it from the loss to the air, because the two curves have almost the same shape near room temperature. So the fitted hA holds both.

Both fits are least squares with Gauss-Newton steps. The uncertainties come from the scatter of the readings about the fit. They count only that scatter, so an error of the room temperature or of the heat capacity comes on top.

## Data

`lab.csv` has the readings of the home lab `lab:htr-cup-cooling`: two mugs over 90 minutes, one with a lid and one open. **These are simulated readings**, as the lab says. They come from hA = 0.28 W/K, k = 3.44e-4 W/Pa for the open mug, noise of 0.04 K and the 0.0625 K step of the probe. Put your own log in the same form, with the columns `t_min` and one temperature for each cup.

## Run

```sh
cd sims
go run ./T1/cooling -out T1/cooling/out
go run ./T1/cooling -log mylog.csv -ta 23.5 -c 1100 -rh 0.7 -out /tmp/cooling
```

Flags: `-log` (the log), `-ta` (the room, 21 C), `-c` (the heat capacity of a cup with its water, 1271.5 J/K), `-rh` (the relative humidity, 0.5), `-runs` (the synthetic runs, 1000) and `-out` (the output folder). The times of the log must start at 0 and grow by equal steps.

## Output

- `curves.csv`: for each cup, the readings, the fit of Newton's law and the fit with evaporation.
- `loss.csv`: the power that the last cup of the log loses to the air and by evaporation, against its temperature, with the share of evaporation.
- `summary.json`: the parameters with their uncertainties, the scatter of the readings about each fit, and the coverage in the synthetic runs.

The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the first command above.

## Tests

- With no evaporation, the integrated curve is Newton's law to 1e-9 K. With all three losses, the heat lost is C times the fall of the temperature to 1 part in 10^8.
- A fit to a curve with no noise gives its parameters back.
- In 1000 synthetic runs with noise of 0.04 K, the fitted tau is within two standard uncertainties of the true value in 95 percent, and within one in 68 percent.
- The log of the lab gives tau = 75.7 min for the mug with the lid and no evaporation from it. For the open mug it gives the values that made the log, and evaporation takes 41 percent of the loss at 67.5 C.
- The command writes the files and refuses a log with unequal steps or a value that is not a number.
