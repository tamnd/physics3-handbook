---
title: What the method cannot give
---

Dimensional analysis gave the form of seven laws in this chapter with a few lines of algebra. It has limits, and a user of the method must know them.

## The constant

The method never finds the pure number $C$. In this chapter the constants were $2\pi$ for the pendulum and the orbit, $\sqrt{1.40}$ for sound, 1 for the string and $1/\sqrt{2\pi}$ for gravity waves. Most are between 0.3 and 10, so an estimate with $C = 1$ often has the right order of magnitude. But it can be wrong by a factor of 6, as for the pendulum. To get $C$, measure it once, as in @ex:dan-pendulum-constant, or solve the equation of motion. A ratio of two cases needs no $C$ at all.

## A function of a pure number

A pure number on the list can enter in any way. The amplitude $\theta_0$ of the pendulum entered @eq:dan-pendulum as a function $f(\theta_0)$ that the method cannot give. The equation of motion gives it, and @fig:dan-amplitude plots it. At 10° the period is 0.19 % longer than in the limit of small swings, and at 90° it is 18 % longer. The method says only that the period of a pendulum of any length grows with the amplitude in the same way.

::: figure fig:dan-amplitude {fig=f1-04-amplitude width=0.8}
The period of a pendulum divided by its period for small swings, against the amplitude $\theta_0$, from the equation of motion. The curve is the function $f(\theta_0)$ of @eq:dan-pendulum divided by $2\pi$. Below about 20° it is flat to within one percent.
:::

Two quantities of one dimension on the list give a pure number too. A pendulum whose bob is a large ball of radius $r$ has the lengths $L$ and $r$. Then $T = \sqrt{L/g}\, f(r/L)$, and the method cannot find $f$. Each extra quantity of a dimension that is on the list already adds one such ratio. Chapter 5 counts these ratios with the pi theorem.

## A missing quantity

Leave $g$ out of the list for the pendulum, and the method fails at once. From $L$ and $m$ no product has the dimension $\mathsf{T}$: the equation for $\mathsf{T}$ reads $0 = 1$. A system with no solution is a sign that the list misses a quantity.

A missing quantity can also give a law that is wrong and looks right. Take waves on the sea, and put the surface tension $\gamma_\mathrm{s}$ on the list in place of $g$. The method gives $v = C\sqrt{\gamma_\mathrm{s}/(\rho\lambda)}$, with no sign of an error. But the law says that a swell of 100 m is slower than a ripple of 1 cm, and the sea shows the opposite. The dimensions check that a law is homogeneous. They cannot check that the list holds the right physics.

## The choice of the list

So the list is where the physics goes in. Each quantity on it is a claim about the mechanism: gravity pulls the bob back, the mass of the planet does not matter, the depth of the sea is too large to count. The method turns these claims into a law, and an experiment tests the law. When the law fails, a claim was wrong. That is how the method helps a physicist learn: it shows what a model predicts before the full theory is known.

::: check chk:dan-limits
1. A student puts $L$, $m$ and $\theta_0$ on the list for the period of a pendulum. What does the method give?
2. Two balls of radius 1 cm and 5 cm hang on threads of 20 cm. Can the method say that both have the same $f(r/L)$? Give a reason.
3. A pendulum swings with the amplitude 90°. Use @fig:dan-amplitude to find the factor $C$ in $T = C\sqrt{L/g}$ for it.
:::
