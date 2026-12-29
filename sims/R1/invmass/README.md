# invmass

The invariant mass of pairs of muons from the CMS open data, and fits of the J/psi and Z peaks. It is the simulation `invmass` of R1, Chapter 9 (docs/plan/volumes/R1.md), and it gives the comparison of the lab lab:cld-dimuons.

The program reads the first 4000 events of record 545 of the CERN Open Data Portal (`events.csv`, with the energy and the momentum of each muon) and the 100 000 masses of the record (`masses.csv`). For each event it computes Mc^2 = sqrt((E1 + E2)^2 - |p1 c + p2 c|^2) and compares it with the column M. For each muon it computes E^2 - |pc|^2, whose median gives the mass of the muon.

It then counts the masses in bins of fixed width in two windows: the J/psi from 2.8 to 3.4 GeV in bins of 20 MeV, and the Z from 76 to 106 GeV in bins of 1 GeV. In each window it fits a bell curve on a straight background, A exp(-(M - mu)^2/2 sigma^2) + B0 + B1 (M - x0), by the largest likelihood with Poisson counts in the bins. The fit is a Newton iteration with weights 1/mu (iteratively reweighted least squares) that halves a step whenever the deviance would grow. The errors come from the inverse of the information matrix. Each centre is compared with the mass of the Review of Particle Physics (`pdg-masses`).

The events are those that triggers for two muons kept, with a mass from 0.3 to 300 GeV. The counts of a peak are therefore not rates of production. The momenta of the teaching file are not calibrated for a measurement, and with 100 000 masses the centres lie several errors below the Review.

## Run

```sh
cd sims
go run ./R1/invmass -out R1/invmass/out
go run ./R1/invmass -lo 2.9 -hi 3.3 -width 0.01
```

Flags: `-events`, `-masses` and `-pdg` (the three files, by default in `../data/R1/`), `-lo`, `-hi` and `-width` (a window of your own and the width of its bins, in GeV, with 0.3 <= lo < hi <= 300 and from 8 to 10 000 bins) and `-out` (the output folder; with none, the program only prints the fits). A window of your own is fitted with one bell curve on a straight background, so it should hold one peak.

## Output

- `spectrum.csv`: the counts of both files in 300 bins of equal width in log M from 0.3 to 300 GeV, as in the opening figure of the chapter.
- `fits.csv`: for each file and each peak, the window, the events in it, the centre and the width with their errors, the deviance with its degrees of freedom, the mass of the Review and how many errors the centre lies from it.
- `summary.json`: the largest difference from the column M, the mass of the muon from the median, the number of muons with E^2 - |pc|^2 below zero, and the fits.

For the 4000 events the J/psi lies at 3.0948 +- 0.0026 GeV and the Z at 91.03 +- 0.20 GeV, both within one error of the Review. For the 100 000 masses the J/psi lies at 3.0934 +- 0.0004 GeV and the Z at 90.81 +- 0.04 GeV, 8 and 10 errors below. The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the first command above.

## Tests

- Two photons of 1 GeV that fly apart have the mass 2 GeV, and two that fly together have none. The mass of a pair is the same after a boost along z.
- The histograms put each mass in the right bin and leave out masses outside their range. The 300 log bins grow by the factor 10^0.01 and end at 300 GeV. The median and the mean of a window with its error are right.
- With counts that equal the expected ones the fit returns the peak it came from. Over many histograms drawn from the Poisson law the centre lies on average at the true one, the spread of the centres is the error that the fit gives within ten percent, and the mean deviance is near the degrees of freedom.
- The command writes its files. The masses from the four-vectors agree with the column M, and the muons have their mass. In the 4000 events the centres of the J/psi and the Z agree with the Review within twice their errors; in the 100 000 masses the errors are smaller and both centres lie well below the Review.
- A window of your own with finer bins finds the J/psi too, and the command refuses windows and bins out of range.
