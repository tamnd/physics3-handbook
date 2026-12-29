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

## Zero frequencies

::: exercise exr:sml-ring {level=2 kind=computation}
Three beads of mass $m$ slide without friction on a fixed horizontal ring. Three equal springs of constant $k$ lie along the ring between neighbours, and they are slack when the beads sit $120^\circ$ apart (@fig:sml-exr-ring). Use the distances $s_1$, $s_2$ and $s_3$ that the beads move along the ring from their balances. (a) Write $\mathsf{M}$ and $\mathsf{K}$. (b) Find the zero mode and the quantity that it keeps. (c) Find the other two frequencies, and explain why they are equal. (d) Give two shapes for them that are orthogonal to each other with the weight $\mathsf{M}$.
:::

::: figure fig:sml-exr-ring {fig=m3-06-exr-ring width=0.5}
Three equal beads on a fixed horizontal ring, joined by three equal springs along the ring, seen from above. Each bead moves along the ring by $s_1$, $s_2$ or $s_3$.
:::

::: exercise exr:sml-cart-kick {level=2 kind=computation}
Take the cart and pendulum of @ex:sml-cart. (a) Flick the cart with the bob at rest. Show that the share $M/(M + m)$ of the energy goes into the zero mode, for any masses. (b) Now leave the cart at rest and tap the bob, so that it starts at \qty{0.20}{m/s}. Find the drift, the amplitude of the swing and the share of the energy in the zero mode. Compare the energy of the swing with that of @ex:sml-cart. (c) Find the frequency of the swing for $M \gg m$ and for $M \ll m$, and describe each motion.
:::

## Stable and unstable balances

::: exercise exr:sml-growth {level=1 kind=computation}
The hoop of @ex:cns-turning-hoop has $R = \qty{0.20}{m}$ and turns at \qty{10}{rad/s}. Take $g = \qty{9.81}{m/s^2}$. (a) Find the growth rate at the bottom, and the time in which a shift grows by a factor e. (b) A bead is let go at rest \qty{0.50}{mm} along the wire from the bottom. When does the cosh of @eq:sml-runaway put it at \qty{0.10}{rad}? (c) A real bead feels friction with $\mu = 0.1$. Near the bottom, up to what angle from the bottom can it rest on this hoop?
:::

::: exercise exr:sml-balances {level=2 kind=computation}
A double pendulum has two equal point masses $m$ on light rods of length $l$. It has four balances: both rods down, both up, and the two mixed ones (@fig:sml-exr-balances). Use the angles $\theta_1$ and $\theta_2$ of the rods from the downward vertical. (a) Show that at each balance $\mathsf{M}$ is $ml^2$ times the matrix with rows $(2, c)$ and $(c, 1)$, with $c = \cos(\theta_1 - \theta_2)$. Show that $\mathsf{K}$ is $mgl$ times the diagonal matrix of $2\cos\theta_1$ and $\cos\theta_2$. (b) Find the two values of $\omega^2$ at each balance, in units of $g/l$. (c) How many directions of fall does each balance have? Which balance is stable?
:::

::: figure fig:sml-exr-balances {fig=m3-06-exr-balances width=1}
The four balances of a double pendulum of two equal point masses. Both rods point down, or the upper down and the lower up, or the upper up and the lower down, or both up. In the two mixed ones the rods are drawn a little apart, so that both show.
:::

::: exercise exr:sml-wire {level=3 kind=derivation}
A bead slides without friction on a wire bent into the parabola $z = \rho^2/(2a)$, where $\rho$ is the distance from the vertical axis. The wire turns about that axis at the rate $\Omega$. (a) Show that the effective potential is $U_\mathrm{eff} = \tfrac12 m(g/a - \Omega^2)\rho^2$ exactly, with no terms of higher order. (b) Find the frequency of small swings about the bottom below $\Omega_0 = \sqrt{g/a}$, and the growth rate above it. (c) The hoop has a fork at $\Omega_\mathrm{c}$, with new balances above it. Show that the parabola has none. What does the bead do at $\Omega = \Omega_0$? (d) Below $\Omega_0$, does the period of a large swing equal that of a small one?
:::

::: exercise exr:sml-shaken {level=2 kind=computation}
A jigsaw moves its blade up and down with a stroke of \qty{2.0}{cm}, 3000 times a minute. A light rod with a small heavy ball at its end is hinged to the blade, so that it can swing in a vertical plane. Use the condition $a^2\omega_\mathrm{d}^2 > 2gl$ of @sec:sml-stability, with $a$ half the stroke. (a) Can the jigsaw hold a rod of $l = \qty{0.10}{m}$ upright? (b) What is the longest rod it can hold upright? (c) The condition comes from an average over the fast shake. Compare $\omega_\mathrm{d}$ with $\sqrt{g/l}$ for the rod of (a), and say whether the shake is fast.
:::

## The Wilberforce pendulum

::: exercise exr:sml-tolerance {level=2 kind=computation}
A Wilberforce pendulum has $\omega_z = \qty{6.0}{rad/s}$, and at the tuning it beats every \qty{25}{s}. (a) Find $\beta$. (b) At least 90 percent of the energy is to reach the turn. By how many percent may $\omega_\theta$ differ from $\omega_z$? (c) What is the beat period at that limit?
:::
