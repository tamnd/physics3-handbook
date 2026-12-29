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
