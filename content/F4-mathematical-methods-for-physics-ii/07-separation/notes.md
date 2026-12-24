---
title: Notes
---

## History

::: note {for=history}
The string came first. In 1747 d'Alembert solved its equation as two shapes that run apart [@dalembert1747]. In 1753 Daniel Bernoulli claimed that every motion of a string is a sum of its modes. Each is a sine that swings at its own frequency, as in @eq:sep-string-modes. He argued from the sound, in which the ear hears the harmonics, and gave no way to find the weights. Euler objected that a sum of sines could not take every shape, such as a pluck with a corner, and d'Alembert objected too. None of them saw that the corner of a pluck is the limit of a series whose weights fall as $1/n^2$, as @eq:sep-pluck shows.
:::

::: note {for=history}
Fourier settled the question for heat. In his memoir of 1807 and his book of 1822 [@fourier1822] he guessed solutions of the heat equation in the form of @eq:sep-product. He found that each fades as an exponential, and summed them to fit the start. He gave the weights as the integrals of @eq:sep-coefficients. He treated the rod, the ring, the sphere and the cube, and claimed that any profile at all is a sum of sines. The claim was too broad. Dirichlet showed in 1829 that the series converges for a profile with a finite number of jumps and bumps.
:::

::: note {for=history}
Henry Wilbraham computed in 1848 the partial sums of the series of a jump, and found the overshoot that does not shrink [@wilbraham1848]. The work was forgotten. Gibbs described the same overshoot in 1899 [@gibbs1899], in a letter to Nature about the curves of a harmonic analyser built by Michelson. It now carries his name. @exr:sep-block meets it at the ends of a rod dipped into ice water.
:::

::: note {for=history}
Hermann von Helmholtz explained the quality of a musical tone by the strengths of its harmonics [@helmholtz1885]. He worked out the energy in each mode for a string plucked or struck at a given point. He showed why a mode with a node at that point is missing. He also discussed where the hammer of a piano strikes, between a seventh and a ninth of the string. That place weakens the harsh seventh and ninth harmonics. @exr:sep-struck follows his reasoning with the numbers of a guitar string.
:::

::: note {for=history}
The plate of @sec:sep-plate is the first problem that Fourier solved with a series in his book [@fourier1822]. He took a plate without end, with its base kept hot and its two long sides kept cold, the long strip of this chapter. He found the series of @eq:sep-plate and summed it to the arctangent of @exr:sep-strip-closed. The ring, the sphere and the cube came after it. The steady plate needs no time, and its series has a closed form to check against.
:::

## Where it goes

This chapter split the heat and wave equations on an interval into modes, and fitted the start with a sine or cosine series. The steps carry over to a drum, where the modes are products of sines in two directions, as on the plate. Chapter 8 shows why the modes are always orthogonal: they solve a Sturm-Liouville problem. On a sphere the same splitting gives the Legendre polynomials and spherical harmonics of Chapter 9. On a disk it gives the Bessel functions of Chapter 10. In Q1 the modes of a particle in a box are the sines of this chapter. The energy levels there grow as $n^2$, as the rates of the rod did. In T1 the slowest mode sets the time a body takes to reach the temperature of its surroundings.

## Data

The aluminium rod has $k = \qty{237}{W/(m.K)}$, $\rho = \qty{2700}{kg/m^3}$ and $c_p = \qty{897}{J/(kg.K)}$, near room temperature, from the CRC handbook [@haynes2016]. That gives $D = \qty{9.79e-5}{m^2/s}$. Copper has $D = \qty{1.16e-4}{m^2/s}$, as in Chapter 6, and steel $D = \qty{4.0e-6}{m^2/s}$, a round value for a stainless steel. The real diffusivity of an alloy may differ by \qty{10}{\%} or more. The readings of @fig:sep-opening and of the exercises come from the series of the text, with perfect foam and perfect contact with the water. The guitar string is the plain steel E string of Chapter 6. The readings of the lab come from the model with a loss. The offsets, lag, noise and steps of \qty{0.0625}{°C} follow the data sheet of the DS18B20 [@maxim2019ds18b20]. The loss $\beta = \qty{9.0e-4}{s^{-1}}$ is close to that of a foam sleeve \qty{2}{cm} thick on a rod of \qty{10}{mm}.

## Other books

Boas [@boas2006, Chapter 13] solves the heat and wave equations by separation, with the same steps as this chapter, and gives many worked problems. Riley, Hobson and Bence [@riley2006, Chapter 21] treat separation in Cartesian, polar and spherical coordinates, and the use of the steady state for inhomogeneous ends. Arfken, Weber and Harris [@arfken2013, Chapter 9] give separation in many coordinate systems. math3:N9 gives the proofs, and math3:N8 the convergence of Fourier series.
