---
title: Notes
---

## History notes

::: note {for=history}
Lorentz brought in a "local time", $t - vx/c^2$, in 1895. For him it was an aid to calculation for bodies that move through the ether, not the time of any clock. In 1904 he gave the full transformation, to all orders in $v/c$, so that Maxwell's equations keep their form in a moving frame [@lorentz1904]. Joseph Larmor had written down the same equations in 1900.
:::

::: note {for=history}
Poincaré gave the transformations their name. In a paper written in 1905 and printed in 1906 he showed that they form a group [@poincare1906]. Two of them in a row make a third, as @der:lrt-two-boosts shows for boosts along one line. He also found that the quantity of @eq:lrt-invariant, with $y$ and $z$ added, is the same in all frames.
:::

::: note {for=history}
Einstein derived the transformation in 1905 from his two postulates and the clocks of @sec:pst-synchronising [@einstein1905d]. His $t'$ is the reading of the clocks of the moving frame. That was the step that Lorentz and Poincaré had not taken. The derivation of @sec:lrt-derivation follows his in spirit, with fewer steps.
:::

::: note {for=history}
In 1910 Ignatowsky showed that the principle of relativity, with the sameness of all places, moments and directions, leaves only two kinds of transformation [@ignatowsky1910]. One is the Galilean transformation. The other is the Lorentz transformation with some fixed speed in place of $c$. Experiment must decide which, and the speed of light settles it. Later authors filled gaps in his argument.
:::

::: note {for=history}
Fresnel proposed the drag in a letter to Arago, printed in 1818 [@fresnel1818]. Arago had found that a prism bends the light of a star by the same angle, whichever way the Earth moves through the ether. Fresnel wanted to explain this. His answer was that a body carries along only the excess of ether inside it. That gives the fraction $1 - 1/n^2$ of the speed of the body, the coefficient of @eq:lrt-drag.
:::

::: note {for=history}
Fizeau reported his experiment to the Académie des sciences on 29 September 1851 [@fizeau1851]. All of his numbers in @sec:lrt-fizeau-lab come from the printed paper in the *Comptes rendus*, volume 33. The tubes and the flow are on page 352. The shifts of 0.23, 0.46, 0.92 and 0.40 fringe are on page 353, and the test with moving air on page 354. The data set `fizeau-1851` keeps these values with their page numbers, and its script checks the scan they were read from. Fizeau gave the nineteen observations only as a mean, so their spread is not known.
:::

::: note {for=history}
Michelson and Morley repeated the experiment in 1886 with wider and longer tubes and a better interferometer [@michelson1886]. They measured the speed of the water on the axis of the tube, where the light passed, and found it 1.165 times the mean speed. Their result was $f = 0.434 \pm 0.02$, against 0.437 from the formula of Fresnel. They judged Fizeau's result correct, and the ether untouched by the motion of the water.
:::

::: note {for=history}
For half a century the drag was read as a property of the ether. In 1907 Max Laue showed in two pages that it follows from Einstein's addition of velocities, with no ether at all [@laue1907]. His step is the one of @der:lrt-drag. Add $c/n$ in the frame of the water to the speed of the water, and keep the first order in $w$.
:::

## Where it goes

The Lorentz transformation is the tool of the rest of the volume. Chapter 5 draws it as a pair of tilted axes on a spacetime diagram, and names the quantity $c^2t^2 - x^2$ the interval. Chapter 6 adds up the time along a world line. Chapter 7 writes the full $4 \times 4$ matrix and makes the coordinates of an event the first example of a four-vector. Energy and momentum transform with the same matrix in Chapter 8. Chapter 10 finds the factor $\gamma(1 - \beta)$ of the light rays in the Doppler shift. Chapter 11 transforms electric and magnetic fields, and the magnetic force turns out to be the electric force seen from a moving frame. The addition of velocities returns in Chapter 7. There the four-velocity of a body transforms with the same matrix as the coordinates, and @eq:lrt-add follows from it. The formula for a velocity across the line of motion gives the aberration of starlight in Chapter 10. On the diagrams of Chapter 5 the axes of a moving frame are calibrated with hyperbolas. The rapidity measures how far along a hyperbola the axes have turned. The rocket of @sec:lrt-rapidity comes back in Chapter 12, where clocks at its front and at its back run at different rates.

## Other books

Taylor and Wheeler [@taylor1992] derive the transformation from the interval and give many worked cases with the rocket and the laboratory. Morin [@morin2017] gives three derivations of the transformation, and checks each of the effects of Chapter 3 against it. French [@french1968] follows the history from Lorentz to Einstein. Rindler [@rindler1991] treats the transformation and its group with care, and derives it without the second postulate. For the addition of velocities and the rapidity, Taylor and Wheeler work with the rapidity from the start and call it the velocity parameter. Morin solves many problems with rapidities and with the rocket of constant proper acceleration. Rindler adds the velocities in three dimensions and derives the drag of Fresnel in a few lines.
