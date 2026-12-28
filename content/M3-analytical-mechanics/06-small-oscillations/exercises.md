---
title: Exercises
---

## Near a balance

::: exercise exr:sml-lj {level=2 kind=derivation}
Two atoms at the distance $r$ have the potential energy $U = U_0\left[(a/r)^{12} - 2(a/r)^6\right]$, the model of Lennard-Jones. (a) Show that the balance is at $r = a$, and that the stiffness there is $K = 72\,U_0/a^2$. (b) Find $U'''(a)$, and show from its sign that the pair resists a stretch more weakly than a squeeze of the same size. (c) For a stretch $s$, compare the cubic term of the Taylor series with the quadratic one. Up to what size of $s$ is the cubic term less than one percent of the quadratic term?
:::

::: exercise exr:sml-third-set {level=2 kind=derivation}
@sec:sml-linearize wrote the double pendulum of two equal point masses in the angles $(\theta_1, \theta_2)$ and in the shifts $(x_1, x_2)$. Use a third pair: the angle $\theta_1$ of the upper rod, and the angle $\phi = \theta_2 - \theta_1$ between the rods. (a) Find $\mathsf{M}$ and $\mathsf{K}$ in these coordinates. Which of them couples the two? (b) Show that $\det(\mathsf{K} - \omega^2\mathsf{M}) = 0$ gives the same two frequencies as in @sec:sml-linearize. (c) Find the ratio $\phi/\theta_1$ in the slower mode.
:::

## The normal modes

::: exercise exr:sml-pendulums-det {level=1 kind=computation}
For the two unequal pendulums of @ex:sml-pendulums, write $\mathsf{K}$ and $\mathsf{M}$ in the shifts $x_1$ and $x_2$. (a) Show that $\omega^2 = g/l$ is a root of $\det(\mathsf{K} - \omega^2\mathsf{M}) = 0$ for any masses and any spring. (b) Find the other root, and check it against @eq:sml-pendulums.
:::

::: exercise exr:sml-unequal-lengths {level=2 kind=computation}
Two pendulums with equal bobs of \qty{0.20}{kg} hang side by side, one on a string of \qty{0.50}{m} and one on a string of \qty{0.40}{m}. A spring with $k = \qty{2.0}{N/m}$ joins the bobs, and it is slack when both hang straight down. Take $g = \qty{9.81}{m/s^2}$. (a) Find the two angular frequencies. (b) Find the two shapes, as the ratio $x_2/x_1$. (c) Check that the shapes are orthogonal with the weight $\mathsf{M}$. Why is there no mode with both bobs in step here?
:::

::: exercise exr:sml-bounds {level=2 kind=computation}
Use the double pendulum of two equal point masses in the shifts $(x_1, x_2)$ of @sec:sml-linearize, with the quotient @eq:sml-quotient. (a) The two rods held in one straight line give the shape $(1, 2)$. What bound does it give on the lower frequency? (b) The shape $(1, 1)$ keeps the lower rod upright. What bound does it give? (c) The shape $(1, -1)$ gives a quotient of $3g/l$. What does this tell you about the higher frequency?
:::

::: exercise exr:sml-least {level=3 kind=derivation}
Show that the lowest $\omega^2$ of a system near a stable balance is the least value of the quotient @eq:sml-quotient over all shapes. Show that the highest $\omega^2$ is its greatest value. Then show that a constraint which forces the shape to obey one linear condition, $\mathbf{c}^\mathsf{T}\boldsymbol\eta = 0$, cannot lower the lowest frequency. Use the welded rulers of @sec:sml-modes as an example.
:::

## Normal coordinates

::: exercise exr:sml-tap {level=2 kind=computation}
The two pendulums of @ex:sml-pendulums hang at rest. A tap gives the light bob a speed of \qty{0.10}{m/s} and leaves the heavy bob at rest. (a) Find $\dot\zeta_1(0)$ and $\dot\zeta_2(0)$, and the share of the energy in each mode. (b) Write $x_1(t)$ and $x_2(t)$. (c) The pull of @ex:sml-start put 26.5 percent of the energy in the first mode. Why does the tap give a different share, and why does the share of the tap not depend on $g$, $l$ or $k$?
:::

## The modes of a molecule

::: exercise exr:sml-counts {level=1 kind=computation}
Use @eq:sml-count to find the number of vibrations of these molecules: water, H$_2$O, which is bent; ammonia, NH$_3$, a pyramid; methane, CH$_4$, a tetrahedron. Do the same for acetylene, C$_2$H$_2$, which is straight, and benzene, C$_6$H$_6$, a flat ring.
:::

::: exercise exr:sml-isotope-bend {level=2 kind=data}
In 1938 Nielsen measured the antisymmetric stretch of $^{13}$CO$_2$ at \qty{2284.5}{cm^-1}, against \qty{2349}{cm^-1} for the ordinary molecule [@nielsen1938]. The bend of the ordinary molecule is at \qty{667}{cm^-1}. (a) Use the ratio @eq:sml-bend-ratio, which has no masses, and the measured stretch of $^{13}$CO$_2$, to predict its bend. (b) Predict the bend again from the masses only, with $m_\mathrm{O} = \qty{15.9949}{u}$, $m_\mathrm{C} = \qty{12.0000}{u}$ and $m_{^{13}\mathrm{C}} = \qty{13.0034}{u}$. (c) The two predictions differ by less than one wave number. What would a measured bend near \qty{648}{cm^-1} tell you about the model of @der:sml-bend?
:::

::: exercise exr:sml-gases {level=1 kind=context}
Nitrous oxide, N$_2$O, is straight with the order N, N, O. Which of these gases have a vibration that infrared light can drive: nitrogen, N$_2$; argon, Ar; hydrogen chloride, HCl; nitrous oxide; and water vapour, H$_2$O? Give a reason for each.
:::
