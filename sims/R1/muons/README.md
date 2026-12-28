# muons

Cosmic-ray muons on the roof of a tall building and at its foot. It is the simulation `muons` of R1, Chapter 3 (docs/plan/volumes/R1.md), and it gives the predictions of the lab lab:tdl-muons.

A detector on the roof counts the muons that come down through the sky. The program takes the spectrum of those muons from the fit of Reyna (2006) to the measured spectra at sea level, I(p, theta) = cos^3(theta) I_V(p cos(theta)). It splits it into 300 momenta from 0.05 to 1000 GeV/c and 30 zenith angles. A flat detector sees each angle with the weight cos(theta) dOmega. Each muon then crosses the air between the roof and the foot, a column of rho h/cos(theta). On the way it loses energy by the Bethe formula for air and may decay. A muon of momentum p covers on average p c tau/m before it decays when its clock runs slow by gamma, and beta c tau when it does not. A muon counts at the foot if it survives and keeps more than the threshold, 5 MeV, that it needs to pass both slabs of the detector. The sum of the counts at the foot over those on the roof is the predicted ratio of the rates.

The program also makes simulated runs of the lab, not a measurement: runs of 30 minutes on the roof and at the foot in turn, with the arrivals at random at the rate 0.28 per second on the roof. That is the rate of coincidences that Axani et al. (2018) measured with two CosmicWatch detectors, one on the other. At the foot the rate is 0.28 times the predicted ratio with dilation.

The fit of Reyna is made for p above 1 GeV/c. Below it the program uses the same formula, so the number of the slowest muons, which are the ones that stop in the air, is a guess. Over 100 m they are 0.03 percent of the counts.

## Run

```sh
cd sims
go run ./R1/muons -out R1/muons/out
go run ./R1/muons -height 200
go run ./R1/muons -above 1380
```

Flags: `-height` (the height of the roof above the foot, 100 m), `-rho` (the density of the air, 1.2 kg/m^3), `-above` (the matter above the place at the foot, 0 g/cm^2; one floor of concrete 20 cm thick is about 46), `-threshold` (5 MeV), `-rate` (0.28 per second), `-runs` (6 at each place), `-minutes` (30 for each run), `-seed` (3) and `-out` (the output folder).

## Output

- `ratio.csv`: the predicted ratio against the height from 0 to 400 m, with dilation, without it, with dilation and no loss of energy, and the fraction of the muons that stop in the air.
- `runs.csv`: the simulated counts of the runs, in the order they are taken.
- `summary.json`: the predictions at the chosen height, the simulated totals, their ratio with its error, and how many errors the ratio lies from each prediction.

For 100 m of air the ratio is 0.9887 with dilation and 0.8177 without. The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the first command above.

## Tests

- The least loss of energy in air is 1.815 MeV cm^2/g near beta gamma = 3.6, as in the tables of the Particle Data Group. A muon of 1 GeV loses about 24 MeV in 100 m of air, and the midpoint rule along the path has the order 2.
- With no loss of energy the survival over 100 m is exp(-L/(beta gamma c tau)), or exp(-L/(beta c tau)) with no dilation, to 1e-12.
- The vertical intensity above 1 GeV/c is 70 /(m^2 s sr) within 10, and a flat detector sees about one muon in each cm^2 each minute (the Particle Data Group).
- With no air every ratio is 1. Over 100 m the ratio without dilation is below 0.9 and with it above 0.97. The muons lost with dilation are those that stop plus those that decay. One floor of concrete stops a few more, and under thirty floors the ratio with dilation falls below 0.8 (to 0.40).
- The simulated runs have the mean and the spread sqrt(N) of the Poisson law, and the same seed gives the same counts. The command writes the files and refuses flags out of range.
