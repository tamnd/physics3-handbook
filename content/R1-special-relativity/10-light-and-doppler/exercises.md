---
title: Exercises
---

## The Doppler factor

::: exercise exr:dop-radar {level=1 kind=computation}
A radar gun sends microwaves of \qty{24.15}{GHz} toward a car that approaches at \qty{30}{m/s}. The car reflects them back to the gun. (a) Show that the echo returns with the frequency $D^2 f$, with $D$ the factor of @eq:dop-factor. (b) Find the shift of the frequency of the echo. (c) How large is the part of the shift that is of second order in $\beta$?
:::

::: exercise exr:dop-relay {level=2 kind=derivation}
A source, a relay ship and a receiver lie on one line. The relay moves away from the source at $0.5c$, and the receiver moves away from the relay at $0.5c$, both in the same direction. The relay receives the light of the source and sends on light of the frequency that it receives. (a) Find the factor from the source to the relay and from the relay to the receiver, and their product. (b) Find the speed of the receiver relative to the source with @eq:lrt-add, and the factor of @eq:dop-factor at that speed. (c) Explain the agreement with the rapidities of @eq:lrt-rapidity-sum.
:::

::: exercise exr:dop-second-order {level=2 kind=computation}
At $\beta = 0.01$, compute to eight decimal places the factor of light, @eq:dop-factor, and the factors of sound $1/(1 - \beta)$ and $1 + \beta$, with $\beta$ the speed divided by the speed of sound. Show that the differences between them are close to the terms of second order in @eq:dop-series.
:::

## Any angle

::: exercise exr:dop-five-angles {level=1 kind=computation}
A source at $0.5c$ gives light of \qty{500}{nm} in its own frame. Find the wavelength that a receiver at rest receives at $\theta = 0$, $60°$, $90°$, $120°$ and $180°$, with $\theta$ measured in the frame of the receiver. Which of these lie in the visible range, from about \qty{380}{nm} to \qty{750}{nm}?
:::

::: exercise exr:dop-no-shift-limits {level=2 kind=derivation}
(a) Show from @eq:dop-no-shift that the angle of no shift tends to $90°$ as $\beta \to 0$, and to $0$ as $\beta \to 1$. (b) At what speed is the angle of no shift $45°$? (c) Find the angle of no shift at $0.99c$ and at $0.999c$.
:::

::: exercise exr:dop-two-formulas {level=3 kind=derivation}
@eq:dop-angle gives the frequency of a photon from its angle $\theta$ in the frame of the receiver, and @eq:dop-angle-source from its angle $\theta'$ in the frame of the source. Show that the two give the same frequency for every photon. (a) Show that $1 - \beta\cos\theta = 1/(\gamma^2(1 + \beta\cos\theta'))$, with $\cos\theta$ from @eq:dop-aberration. (b) Use (a) to show that the two formulas agree. (c) Check the result on the ray with $\theta = 90°$.
:::

## Aberration

::: exercise exr:dop-headlight-electron {level=1 kind=computation}
An electron has the energy \qty{1}{GeV}. Find the half angle of its headlight cone, in milliradians and in degrees. The rest energy of the electron is \qty{0.511}{MeV}.
:::

::: exercise exr:dop-ship-star {level=2 kind=computation}
A ship moves at $0.5c$ through a field of stars at rest. A star lies at $90°$ to the motion in the frame of the stars. (a) At what angle from the direction of motion does the crew see the star? (b) By what factor is its light shifted for the crew? (c) Where in the sky of the crew do the stars lie that are behind the ship in the frame of the stars?
:::

::: exercise exr:dop-cone-energy {level=3 kind=computation}
A source moves with $\gamma = 10$ and sends light equally in all directions in its own frame. (a) Find $\beta$ and the half angle of the headlight cone. (b) Find the energy of a photon in the laboratory, in units of its energy in the frame of the source, for $\theta' = 0$, $90°$ and $180°$. (c) One ray keeps its energy. Find its angle in the frame of the source and in the laboratory, and compare the second with @eq:dop-no-shift.
:::

## Ives and Stilwell

::: exercise exr:dop-is-h3 {level=1 kind=computation}
On the plate of @ex:dop-hbeta the ions $\mathrm{H_3^+}$ had the same energy as the ions $\mathrm{H_2^+}$, whose atoms moved at $\beta = 3.806 \times 10^{-3}$. (a) Find the speed of the atoms from $\mathrm{H_3^+}$. (b) Find the first-order shift $\beta\lambda_0$ of H-beta, \qty{486.1}{nm}, and the shift of the mean of the two lines. (c) Ives and Stilwell measured \qty{2.15}{pm} for these atoms. What fraction of the prediction is that?
:::

::: exercise exr:dop-ring-lasers {level=2 kind=computation}
In the storage ring of @sec:dop-ives-stilwell the two lines of the ions $^7\mathrm{Li}^+$ have $\nu_1 = \qty{546455143.0}{MHz}$ and $\nu_2 = \qty{546474960.7}{MHz}$ at rest. The ions absorbed the parallel laser at $\nu_\mathrm{p} = \qty{777210326.98}{MHz}$ and the antiparallel one at $\nu_\mathrm{a} = \qty{384225534.98}{MHz}$ [@botermann2014]. (a) Show that $\nu_\mathrm{p}\nu_2/(\nu_\mathrm{a}\nu_1) = (1 + \beta)/(1 - \beta)$, and find $\beta$. (b) Find the wavelengths of the two lasers. (c) Compute $\sqrt{\nu_\mathrm{a}\nu_\mathrm{p}/(\nu_1\nu_2)} - 1$, and compare it with the error $2.3 \times 10^{-9}$.
:::

## Redshifts and jets

::: exercise exr:dop-z-large {level=1 kind=computation}
Two quasars have $z = 2$ and $z = 6$. (a) Find the speeds that @eq:dop-z-beta gives. (b) Why are these not the speeds at which the quasars move away from us?
:::

::: exercise exr:dop-jet-five {level=2 kind=computation}
A blob in a jet seems to cross the sky at $5c$. (a) Find the least $\gamma$ that it can have, and the largest angle between its motion and the line toward us. (b) Let the blob have $\beta = 0.99$. Find the two angles at which it seems to move at $5c$, and the angle at which its apparent speed is largest.
:::

::: exercise exr:dop-jet-clock {level=3 kind=derivation}
A blob in a jet carries a clock, which ticks once in the proper time $\tau$. (a) Show that the ticks reach us $\tau/D$ apart, with $D$ the Doppler factor of @eq:dop-angle. (b) The blob of @ex:dop-jet ages one year. How long do we watch it age? (c) Answer the same for the blob of the jet that recedes.
:::

## The lab

::: exercise exr:dop-gnss-drift {level=1 kind=computation}
The clock of a phone runs fast by 0.8 parts in a million. (a) By how much does that change every rate in the log, in metres per second? (b) By how much does it change every Doppler shift at \qty{1575.42}{MHz}? (c) Compare both with @ex:dop-gps-shift.
:::

::: exercise exr:dop-gnss-elevation {level=2 kind=computation}
A satellite of GPS passes overhead on an Earth that does not turn, with the numbers of @ex:dop-gps-shift. (a) Show that the angle $\varphi$ at the centre between you and the satellite, at the elevation $e$ above the horizon, has $\varphi = 90° - e - \arcsin(R\cos e/a)$. (b) Find the rate and the Doppler shift at $e = 45°$, with $\dot\rho = vR\sin\varphi/\rho$. (c) Find them at $e = 90°$.
:::
