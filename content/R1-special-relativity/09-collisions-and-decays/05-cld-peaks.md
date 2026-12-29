---
title: "Peaks: J/ψ, Υ and Z in dimuons"
---

The opening spectrum has peaks where the invariant mass of the two muons equals the mass of a particle that decayed into them. This section asks what sets the width of a peak, how a fit finds its centre, and how close the centres come to the masses of the Review of Particle Physics.

## The width of a peak

A particle that decays does not have one sharp mass. If it lives for the mean time $\tau$, its rest energy is spread over a width

$$
\Gamma = \frac{\hbar}{\tau} ,
$$ {#eq:cld-width}

and the invariant masses of its daughters follow the curve

$$
N(M) \propto \frac{(\Gamma/2)^2}{(Mc^2 - M_0 c^2)^2 + (\Gamma/2)^2} ,
$$ {#eq:cld-bw}

which has its top at the mass $M_0$ and falls to half its height at $M_0 c^2 \pm \Gamma/2$. So $\Gamma$ is the full width at half height. The Z has $\Gamma = \qty{2.4955}{GeV}$ [@navas2024], and @eq:cld-width gives $\tau = \qty{6.582e-25}{GeV.s}/\qty{2.4955}{GeV} = \qty{2.64e-25}{s}$, the lifetime of the opening. The J/ψ is far narrower, $\Gamma = \qty{92.6}{keV}$, and lives $\qty{7.1e-21}{s}$. The Υ(1S) has $\Gamma = \qty{54.0}{keV}$ and lives $\qty{1.2e-20}{s}$.

## The width that the detector adds

CMS measures the momentum of each muon from the bend of its track in a magnetic field, to about one percent at these energies. The error passes into $M$. A peak in the data is the curve of @eq:cld-bw smeared by this error, which a bell curve of width $\sigma$ describes. Here $\sigma$ is not a full width: a bell curve falls to half its height $1.18\sigma$ from its centre, so its full width at half height is $2.35\sigma$. For the J/ψ, $\sigma$ is 335 times the natural width $\Gamma$, and the peak shows only the detector.

@fig:cld-peaks shows the three regions of the spectrum with bins of fixed width, and a fit to each: a bell curve on a straight background. The fit makes the sum of the squared differences, each divided by the count, as small as possible.

::: figure fig:cld-peaks {fig=r1-09-peaks width=1 interactive=cld-peaks}
Three regions of the CMS spectrum of @fig:cld-opening with bins of fixed width, and a fit of bell curves on a straight background. (a) The J/ψ, in bins of \qty{10}{MeV}. (b) The three Υ states, in bins of \qty{40}{MeV}. (c) The Z, in bins of \qty{0.5}{GeV}. The ticks on the axis mark the masses of the Review of Particle Physics [@navas2024].
:::

The fits give these centres and widths:

| peak | fitted $Mc^2$ (GeV) | $\sigma$ (GeV) | $\sigma/M$ | Review (GeV) |
|---|---|---|---|---|
| J/ψ | $3.0936 \pm 0.0004$ | 0.031 | 1.0 % | 3.0969 |
| Υ(1S) | $9.447 \pm 0.003$ | 0.102 | 1.1 % | 9.4604 |
| Υ(2S) | $10.003 \pm 0.009$ | | | 10.0234 |
| Υ(3S) | $10.343 \pm 0.011$ | | | 10.3551 |
| Z | $90.83 \pm 0.04$ | 2.09 | 2.3 % | 91.188 |

For the Z the fitted $\sigma$ holds both widths. Its full width at half height, $2.35 \times 2.09 = \qty{4.9}{GeV}$, is about twice the natural width of \qty{2.50}{GeV}, and the detector adds the rest. The J/ψ peak holds about 6500 events above the background, the Υ(1S) about 2400 and the Z about 4000.

## How close the centres come

Every centre lies below the mass of the Review, by 0.11 percent for the J/ψ, 0.14 percent for the Υ(1S) and 0.40 percent for the Z. The statistical errors are smaller than these gaps. Two effects push the centres down. The muons sometimes give off a photon as they leave, which carries part of the energy away from the pair. And the momenta in this teaching file are not calibrated as they are for a published measurement; the record says that the files do not suit a full analysis [@mccauley2017].

Differences of masses are less sensitive to a common error of scale. The fit puts the Υ(2S) \qty{0.556}{GeV} above the Υ(1S), against \qty{0.563}{GeV} in the Review, and the Υ(3S) \qty{0.896}{GeV} above it, against \qty{0.895}{GeV}.

## Three discoveries

Two letters in one issue of December 1974 reported the J/ψ. At Brookhaven, a beam of protons on beryllium made pairs of electrons with a narrow peak at \qty{3.1}{GeV} [@aubert1974]. At SLAC, a collider of electrons and positrons found a sharp peak in the rate of collisions at \qty{3.105}{GeV} [@augustin1974]. In 1977 at Fermilab, protons of \qty{400}{GeV} on nuclei made 9000 pairs of muons above \qty{5}{GeV}, with a peak at \qty{9.5}{GeV}, the Υ [@herb1977]. In 1983 the proton and antiproton collider of CERN made the Z, seen in four pairs of electrons and one pair of muons near \qty{95}{GeV} [@arnison1983]. Each was a peak in an invariant mass, computed as in @sec:cld-invariant-mass.

::: check chk:cld-peaks
1. The ψ(2S) has $\Gamma = \qty{0.293}{MeV}$. Find its lifetime.
2. A peak at \qty{3.1}{GeV} has the width $\sigma = \qty{31}{MeV}$ in the data. Is that its natural width? Give a reason.
3. Why does a common error of a few parts per thousand in all momenta shift the centres of the peaks but hardly change the difference of the Υ(2S) and Υ(1S) masses?
:::
