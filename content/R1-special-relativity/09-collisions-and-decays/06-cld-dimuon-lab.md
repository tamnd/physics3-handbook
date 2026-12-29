---
title: "Lab: masses from the muons of CMS"
---

The spectrum of the opening came from 100 000 numbers that CMS computed. This lab computes them again from the momenta, finds the J/ψ and the Z, takes off the background under each peak, and compares the centres with the Review of Particle Physics.

::: lab lab:cld-dimuons (Masses from the muons of CMS) {kind=data data=cms-dimuons}
*Goal.* Compute the invariant mass of pairs of muons from their energies and momenta, find the J/ψ and the Z, and compare their masses with the values of the Review.

*Data.* The data set `cms-dimuons` holds two files from record 545 of the CERN Open Data Portal [@mccauley2017]. The file `masses.csv` holds the invariant masses of all 100 000 pairs, and `events.csv` holds the first 4000 events of the record with the energy and momentum of each muon. The data set `pdg-masses` holds the masses of 20 particles from the Review [@navas2024].

The events are not a fair sample of what the collisions made. Triggers decided which collisions CMS wrote down at all, and they keep pairs of some masses more readily than others. CERN then kept events with two muons of opposite charge and an invariant mass between \qty{0.3}{GeV} and \qty{300}{GeV}. So the number of events in a peak counts the decays that passed this chain of choices. The heights of the J/ψ and Z peaks are not the rates at which the collider made these particles, and their ratio is not a ratio of rates.

*Method.* (1) For each muon of `events.csv`, compute $E^2 - |\mathbf{p}c|^2$ in $\unit{GeV^2}$. (2) For each event, compute the mass with @eq:cld-invariant-mass,
$$ Mc^2 = \sqrt{(E_1 + E_2)^2 - |\mathbf{p}_1 c + \mathbf{p}_2 c|^2} , $$
and compare it with the column `M`. (3) Draw a histogram of `masses.csv` with bins of equal width in $\log M$, as in @fig:cld-opening, and find the peaks. (4) For the J/ψ, count the $N$ events in the window from \qty{3.0}{GeV} to \qty{3.2}{GeV}. Count also the events in two side bands, from \qty{2.8}{GeV} to \qty{2.9}{GeV} and from \qty{3.3}{GeV} to \qty{3.4}{GeV}. (5) Take off the background and find the centre of the peak with its uncertainty, as below. (6) Do the same for the Z, with the window from \qty{86}{GeV} to \qty{96}{GeV} and the side bands from \qty{76}{GeV} to \qty{81}{GeV} and from \qty{101}{GeV} to \qty{106}{GeV}. Use first `events.csv`, then `masses.csv`, and compare each centre with `pdg-masses`.

*The background.* Not every pair in the window comes from the particle. Pairs from other sources spread smoothly over all masses, and some of them fall in the window too. The side bands lie away from the peak, so they show mostly this background. Together they are as wide as the window, so if the background is flat, their count $N_\mathrm{b}$ estimates the background in the window. The peak then holds $N_\mathrm{s} = N - N_\mathrm{b}$ events. A flat background has its mean at the middle $M_\mathrm{c}$ of the window, so the sum of the masses in the window holds $N_\mathrm{b} M_\mathrm{c}$ from the background. Take it off and divide by $N_\mathrm{s}$:

$$
\bar{M}_\mathrm{s} = \frac{\sum M - N_\mathrm{b} M_\mathrm{c}}{N_\mathrm{s}} .
$$ {#eq:cld-side-band}

The width $\sigma$ of the peak follows in the same way from the sum of the squares of the masses.

*The uncertainty.* Each event of the peak is one draw from a bell curve of width $\sigma$. The mean of $N_\mathrm{s}$ such draws scatters about the true centre by

$$
\delta \bar{M}_\mathrm{s} = \frac{\sigma}{\sqrt{N_\mathrm{s}}} .
$$ {#eq:cld-peak-error}

The centre is known far better than the width of the peak: four times better for 16 events, a hundred times better for 10 000. The background adds to this uncertainty, because $N_\mathrm{b}$ is itself a count that scatters. For the Z in `events.csv`, @eq:cld-peak-error gives \qty{0.16}{GeV}, and the fit below, which counts the background too, gives \qty{0.20}{GeV}.

*Results.* Step (1) gives the median $\qty{0.011164}{GeV^2}$, so $mc^2 = \qty{0.10566}{GeV}$, the mass of the muon. This checks the arithmetic of the file, not the mass. The tracker measures only the momentum of a muon, and its energy must come from the momentum and the known mass. For 39 of the 8000 muons the difference is negative, because the columns keep four decimals and $E^2$ and $|\mathbf{p}c|^2$ are nearly equal.

Step (2) agrees with the column for all 4000 events to \qty{0.017}{GeV}. The largest differences are below \qty{3.5}{GeV}, where the masses are small and the momenta can be large.

The bands of the J/ψ hold almost none of its events. The Z is wider, and the curve of @eq:cld-bw has long tails: between 2 and 3 percent of the Z events fall in its two bands. They count as background, so $N_\mathrm{s}$ comes out that much too small, but they lie on both sides and hardly move the centre. The window from \qty{86}{GeV} to \qty{96}{GeV} also cuts the peak about $2.4\sigma$ from its centre, and the cut lifts the mean by about \qty{0.02}{GeV}, toward the Review. Neither effect explains the gap of the Z below.

The histogram of step (3) shows the peaks of @fig:cld-opening. Steps (4) to (6) give these numbers:

| peak | file | $N$ | $N_\mathrm{b}$ | $N_\mathrm{s}$ | $\sigma$ (GeV) | $\bar{M}_\mathrm{s} c^2$ (GeV) | Review (GeV) |
|---|---|---|---|---|---|---|---|
| J/ψ | `events.csv` | 184 | 9 | 175 | 0.032 | $3.0948 \pm 0.0024$ | 3.0969 |
| J/ψ | `masses.csv` | 7279 | 608 | 6671 | 0.032 | $3.0927 \pm 0.0004$ | 3.0969 |
| Z | `events.csv` | 163 | 7 | 156 | 1.98 | $91.04 \pm 0.16$ | 91.188 |
| Z | `masses.csv` | 4454 | 311 | 4143 | 2.00 | $90.812 \pm 0.031$ | 91.188 |

With 4000 events, both centres agree with the Review within one uncertainty. With all 100 000, the uncertainties are 6 and 5 times smaller. The J/ψ then lies \qty{4.2}{MeV} below the Review, 11 times its uncertainty of \qty{0.39}{MeV}. The Z lies \qty{0.38}{GeV} below, 12 times its uncertainty. A small shift common to all events shows only when $1/\sqrt{N}$ has made the uncertainty smaller than the shift. @sec:cld-peaks names two causes: photons that the muons give off, and momenta that are not calibrated for a measurement.

*Comparison.* The simulation `invmass` repeats steps (2) to (6) with a fit instead of side bands. It counts the masses in bins, of \qty{20}{MeV} from \qty{2.8}{GeV} to \qty{3.4}{GeV} and of \qty{1}{GeV} from \qty{76}{GeV} to \qty{106}{GeV}. It then fits a bell curve on a straight background, with the counts of each bin scattering by the Poisson law. For `events.csv` it finds the J/ψ at $\qty{3.0948}{GeV} \pm \qty{0.0026}{GeV}$ and the Z at $\qty{91.03}{GeV} \pm \qty{0.20}{GeV}$, both within one uncertainty of the Review. For `masses.csv` it finds $\qty{3.0934}{GeV} \pm \qty{0.0004}{GeV}$ and $\qty{90.81}{GeV} \pm \qty{0.04}{GeV}$, 8 and 10 uncertainties below. The uncertainties of the fit are a little larger than those of @eq:cld-peak-error, because the fit also counts the scatter of the background.

Try other bins in step (3), or in `invmass` with the flags `-lo`, `-hi` and `-width`. With bins of \qty{1}{MeV} near \qty{3.1}{GeV}, does the J/ψ peak get narrower? What sets its width?
:::
