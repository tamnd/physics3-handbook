---
title: Notes
---

## History

::: note {for=history}
Galileo wrote in 1638 that a pendulum takes the same time for large and small swings [@galilei1638, First Day], and for a small swing his rule holds well. Huygens found in 1673 that it is not exact for a bob on a circle: the large swings are slower. He showed that a bob that moves on a cycloid has the same period for every amplitude, and he built clocks with curved plates beside the thread to force the bob onto that curve [@huygens1986]. The plates brought new errors of their own, and clockmakers soon preferred a small, steady swing on a circle. Brook Taylor printed the general series that bears his name in 1715 [@taylor1715]. Gregory and Newton had used such series before him, and Lagrange later gave the form of the remainder that @sec:ser-error uses. Gauss found in 1799 that the arithmetic-geometric mean gives the complete elliptic integral, which is the integral of the pendulum period [@cox1984]. The closed formula for the gravity on a rotating ellipsoid is due to Somigliana, and the World Geodetic System 1984 uses it [@nima2000].
:::

## Where it goes

Every later chapter of this volume expands in a small parameter. Chapter 3 finds the work done on a rubber band as an integral, and its rules for integrals by computer are the midpoint rule that @sec:ser-pendulum used on the period integral. Chapter 5 asks how heat flows in a room. It writes the change of the temperature over a small step as the gradient times the step, which is the Taylor series in three dimensions to first order. Chapter 11 finds the natural motions of a tower of rulers; its equation $\mathsf{M}\ddot{\mathbf{x}} = -\mathsf{K}\mathbf{x}$ is the harmonic approximation of @sec:ser-equilibrium with many coordinates. Chapter 12 cools a cup of coffee with the rate law of @sec:ser-rates. Chapter 13 drives the harmonic oscillator of @sec:ser-equilibrium in an RLC circuit, and Chapter 14 replaces the powers of a Taylor series by sines and cosines. Outside this volume, M2 builds the theory of oscillations on the harmonic approximation, and every perturbation method of quantum mechanics is a series in a small parameter.

## Series that do not converge

Some series in physics do not converge at all, but their first terms are still useful. The series of quantum electrodynamics in the fine-structure constant $\alpha \approx 1/137$ cannot converge [@dyson1952]. Yet its first five terms give the magnetic moment of the electron to about one part in $10^{12}$ [@fan2023]. A series of this kind is called asymptotic. For a fixed number of terms, the error goes to zero as the small parameter goes to zero. For a fixed small parameter, more terms help only up to a point. The rule of @sec:ser-error, that the first term left out estimates the error, still holds up to that point. Stop where the terms stop shrinking.

## Other books

Feynman, Leighton and Sands [@feynman1963, Chapter 22] build the exponential and the logarithm from series and compute them by hand. Nelson and Olsson [@nelson1986] give the corrections that a pendulum needs to measure $g$ well, among them the amplitude correction of @sec:ser-pendulum, the size of the bob, the mass of the string and the air. The report of the World Geodetic System [@nima2000] gives the normal gravity of @exr:ser-wgs84 with all its constants. Staacks and his colleagues [@staacks2018] describe phyphox, whose acoustic stopwatch the lab can use.
