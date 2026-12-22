---
title: Notes
---

## History

::: note {for=history}
Oersted published his discovery in Latin on 21 July 1820. Before the end of the year Biot and Savart had measured the $1/r$ field of a long wire [@biot1820], and Ampère had shown the forces between currents. Laplace gave the law for a current element that adds up to the measured field. Ampère spent the next six years on careful null experiments, in which a movable wire stays still under the forces of several currents, and summed them up in 1826 [@ampere1826]. Maxwell called him "the Newton of electricity". The definition of the ampere by the force between wires was adopted in 1948, and replaced in 2019 by the definition through the elementary charge [@bipm2019].
:::

## Where it goes

Chapter 9 shows that a magnet is a collection of small current loops in its atoms, each a dipole as in @eq:bsv-dipole, and adds the field of matter to Ampère's law. Chapter 10 makes the flux of $\mathbf{B}$ through a loop change in time, and finds that it drives a current. Chapter 11 computes the energy stored in the field of a solenoid. Chapter 12 finds that Ampère's law in the form @eq:bsv-curl-b fails when charge collects, and adds the missing term. With it, Chapter 13 finds waves that travel at $1/\sqrt{\mu_0\varepsilon_0}$, the speed of light.

## The force between two circles

The coil balance of @sec:bsv-coil-lab needs the force between two circles of radius $R$ on one axis, at the distance $d$, each with the current $I$. The Biot-Savart law gives it in closed form with the complete elliptic integrals $K$ and $E$ of the parameter $m = 4R^2/(4R^2 + d^2)$:
$$ F = \frac{\mu_0 I^2 d \sqrt{m}}{4R}\left[\frac{2 - m}{1 - m}\,E(m) - 2K(m)\right] . $$
When $d$ is small compared with $R$, it tends to $\mu_0 I^2 R/d$, the force between two straight wires of length $2\pi R$. When $d$ is large, it tends to $3\pi\mu_0 I^2 R^4/(2d^4)$, the force between two dipoles. The ratio of $F$ to $\mu_0 I^2 R/d$ is the factor $\eta$ of @eq:bsv-lab-balance. For $R = \qty{4.5}{cm}$ it is 0.999 at $d = \qty{1}{mm}$, 0.949 at \qty{10}{mm}, 0.904 at \qty{15}{mm} and 0.851 at \qty{20}{mm}. Two coils of $N$ turns in thin bands give $N^2$ times this force.

## The field by numerical integration

The program `sims/E1/biot-savart` cuts each wire into short straight pieces and adds the fields of the pieces by the Biot-Savart law, at any point on the axis or off it. The values for the loop, the solenoid and the Helmholtz pair in this chapter agree with it. On the axis of a loop of radius \qty{10}{cm} with \qty{1}{A}, the sum gives \qty{6.283}{\mu T} at the centre and agrees with @eq:bsv-loop-axis to 1 part in $10^{13}$. Off the axis it agrees with the closed form in $K$ and $E$. A solenoid of radius \qty{2}{cm} and length \qty{20}{cm} with 200 turns and \qty{1}{A} has $\mu_0 n I = \qty{1.257}{mT}$. The sum gives \qty{1.232}{mT} at the centre, 2 percent less, and \qty{0.625}{mT} at each end, close to one half of $\mu_0 n I$. On the axis the field stays within 1 percent of its centre value for \qty{3.8}{cm} to each side of the centre, against \qty{10}{cm} from the centre to each end.

For a Helmholtz pair of radius $R$, the size of the field stays within 1 percent of $B_0$ out to $0.314R$ along the axis, and out to $0.378R$ from the axis in the midplane. The series $1 - \tfrac{144}{125}z^4/R^4$ gives $0.305R$ on the axis. Within 0.1 percent, the two distances are $0.173R$ and $0.217R$.

The spacing $d = R$ makes the field flattest at the centre, but it does not give the longest region within 1 percent. When the coils are farther apart, the field has a shallow dip at the centre and a low peak on each side. At $d = 1.116R$ the peaks are 1 percent above the centre value, and the field stays within 1 percent of $B_0$ out to about $0.50R$ on the axis, 1.6 times as far as at $d = R$. For 0.1 percent the best spacing is $d = 1.036R$, with the distance $0.272R$. The spacing of a pair of coils thus depends on the tolerance that the experiment needs.

## Other books

Purcell and Morin [@purcell2013] derive the field of a current from the electric field and special relativity in their Chapter 5, and then treat the Biot-Savart law, Ampère's law and the curl in their Chapter 6, at the level of this volume. Griffiths [@griffiths2017] treats the same topics in his Chapter 5, with more vector calculus. Feynman, Leighton and Sands [@feynman1964] give the field of currents in their Chapters 13 and 14, and explain why the magnetic field is a relativistic effect of the electric field.
