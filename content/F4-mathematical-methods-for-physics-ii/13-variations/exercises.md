---
title: Exercises
---

## The opening

::: exercise exr:var-predict-check {level=1 kind=computation}
Go back to @fig:var-predict and to your prediction. A bead slides without friction from rest, \qty{1.0}{m} down and \qty{2.0}{m} along. (a) Find its time on the straight ramp and on the drop with a level run. (b) The arc of the circle has its centre at the height of the start, \qty{1.25}{m} along, and the radius \qty{1.25}{m}. Let $\theta$ be the angle turned from the start. Show that the time is $\sqrt{r/2g}\int_0^{\theta_\mathrm{e}}\mathrm{d}\theta/\sqrt{\sin\theta}$, find $\theta_\mathrm{e}$, and evaluate the integral with a program. (c) Put the three in order. Check your prediction, and place the cycloid of @ex:var-cycloid in the order.
:::

## Numbers from paths

::: exercise exr:var-chords {level=1 kind=derivation}
Galileo let balls run down straight chords of a vertical circle, all from its top point (@fig:var-exr-chords). (a) A chord makes the angle $\alpha$ with the vertical. Show that its length is $D\cos\alpha$, where $D$ is the diameter, and that a bead slides down it from rest in $\sqrt{2D/g}$, whatever $\alpha$ is. (b) Find the time for $D = \qty{1.0}{m}$. (c) Take straight tracks from a point to a slanted line below it. Use the result to explain why the fastest does not meet the line at a right angle.
:::

::: figure fig:var-exr-chords {fig=f4-13-exr-chords width=0.6}
Chords of a vertical circle of diameter $D$, all from its top point, at the angles $0^\circ$, $30^\circ$, $50^\circ$ and $70^\circ$ to the vertical. Beads let go together at the top reach the circle together. On the way they lie on a smaller circle through the top (dashed).
:::

::: exercise exr:var-length-values {level=1 kind=computation}
(a) Use @eq:var-length to find the length of $y = x^2$ from $x = 0$ to $x = 1$, by the substitution $2x = \sinh u$ or with a program. (b) Compare it with the length of the chord from $(0, 0)$ to $(1, 1)$. (c) Find the time @eq:var-time of a bead on the chord, with lengths in metres.
:::

::: exercise exr:var-trial-program {level=2 kind=computation}
Write a program that finds the time @eq:var-time on the tracks $y_a$ of @eq:var-family. (a) The integrand grows like $1/\sqrt{x}$ near the start. Show that the substitution $x = u^2$ removes this, and write the integral in $u$. (b) Use the midpoint rule with $N$ steps in $u$. Check that $a = 0$ gives \qty{1.010}{s}, and that doubling $N$ changes the times of @fig:var-trials only in the fourth figure. (c) Find the best $a$ to two figures, and its time. Compare it with the cycloid's \qty{0.806}{s}.
:::

## The Euler-Lagrange equation

::: exercise exr:var-el-sinh {level=2 kind=derivation}
Let $J[y] = \int_0^1 (y'^2 + y^2)\,\mathrm{d}x$ with $y(0) = 0$ and $y(1) = 1$. (a) Find the stationary path. (b) Show that $J$ on it is $\coth 1 = 1.313$. (c) Find $J$ on the straight line $y = x$, and check that it is larger. (d) Show that $J$ has a minimum there, by Legendre's condition and by writing $J[y + \varepsilon\eta]$ out in full.
:::

::: exercise exr:var-can-helix {level=2 kind=computation}
An ant walks on a can of radius \qty{3.3}{cm} and height \qty{11.5}{cm}, from a point on the bottom rim to the opposite point on the top rim (@fig:var-exr-can). (a) Describe a path on the side of the can by its height $z(\theta)$ against the angle round the can. Write its length as a functional, and show that the stationary path has $z' = $ constant, a helix. (b) Find its length. (c) Compare it with the path straight up and then across the lid, and with the path half round the bottom rim and then straight up. (d) Explain the helix by cutting the side of the can along a line and laying it flat.
:::

::: figure fig:var-exr-can {fig=f4-13-exr-can width=0.8}
(a) A can of radius \qty{3.3}{cm} and height \qty{11.5}{cm}, and three paths of an ant from A on the bottom rim to B on the top rim, opposite. They are the helix, up the side and across the lid, and half round the rim and up. (b) The side of the can cut open and laid flat, where the helix is a straight line.
:::

::: exercise exr:var-polar-line {level=2 kind=derivation}
In polar coordinates the length of a curve $r(\theta)$ is $\int\sqrt{r^2 + r'^2}\,\mathrm{d}\theta$. (a) The integrand holds no $\theta$. Use @eq:var-first-integral-x to show that $r^2/\sqrt{r^2 + r'^2} = C$ on a stationary path. (b) Show that $r = C/\cos(\theta - \theta_0)$ satisfies it. (c) Show that this curve is a straight line, and give the meaning of $C$ and $\theta_0$.
:::

::: exercise exr:var-second-n2 {level=2 kind=computation}
Bend the ramp of @ex:var-bend into $y = x/2 + \varepsilon\sin(\pi x)$, with two humps instead of one. (a) Use @eq:var-second-variation to find how much longer the track becomes. (b) Compare with the one-hump bend of the same $\varepsilon$, and explain the factor. (c) Say which bends of a given size lengthen the track least, and why.
:::

::: exercise exr:var-soap-film {level=3 kind=computation}
A soap film spans two wire rings of radius \qty{5.0}{cm}, on one axis, \qty{6.0}{cm} apart (@fig:var-exr-soap). Its area is least. (a) Let $y(x)$ be the radius of the film at the distance $x$ from the middle. Show that its area is $2\pi\int y\sqrt{1 + y'^2}\,\mathrm{d}x$, and that the stationary surfaces have $y = a\cosh(x/a)$. (b) Show that $a\cosh(3/a) = 5$ in centimetres has two solutions, and find them. (c) The area of the surface is $\pi a\,(2x_0 + a\sinh(2x_0/a))$, with $x_0$ half the gap. Find it for both. (d) Two flat films, one in each ring, have the area $2\pi R^2$. Compare. (e) Show that no such surface exists when the gap is larger than $1.33$ times the radius of the rings.
:::

::: figure fig:var-exr-soap {fig=f4-13-exr-soap width=0.8}
Two rings of radius \qty{5.0}{cm}, \qty{6.0}{cm} apart, and the two catenoids that span them, of neck radius \qty{3.73}{cm} and \qty{1.76}{cm}. The thin waist (dashed) is not a minimum of the area.
:::

## The fastest slide

::: exercise exr:var-cycloid-11 {level=2 kind=computation}
The end is \qty{1.0}{m} along and \qty{1.0}{m} down. (a) Find $\phi$ and $R$ of the cycloid through it with @eq:var-cycloid-end. (b) Find the time on it and on the straight chord. (c) Decide whether the cycloid dips below the end. Find the angle at which the track meets the end.
:::

::: exercise exr:var-climb {level=1 kind=computation}
On the cycloid of @ex:var-cycloid, (a) find the time from the lowest point to the end, and (b) the speed at the lowest point and at the end. (c) A bead is let go from rest at the depth \qty{0.90}{m} on the same cycloid. Find when it reaches the lowest point.
:::

::: exercise exr:var-huygens-clock {level=2 kind=computation}
In Huygens's clock (@fig:var-exr-clock) the bob swings on a cycloid of radius $R$, and the time from either end of a swing to the bottom is $\pi\sqrt{R/g}$. (a) Show that the period is $4\pi\sqrt{R/g}$, the period of a simple pendulum of length $4R$. (b) Find $R$ and $4R$ for a period of \qty{2.0}{s}. (c) A simple pendulum of the same length with a swing of $20^\circ$ has a period longer by a factor of about $1 + \theta_0^2/16$. Find how many seconds a day a clock with such a pendulum would lose against the cycloid clock.
:::

::: figure fig:var-exr-clock {fig=f4-13-exr-clock width=0.6}
Huygens's clock. A pendulum of length $4R$ hangs between two cheeks shaped as cycloids of radius $R$. As it swings, the thread wraps round a cheek, and the bob moves on a cycloid of the same size.
:::

## Constraints

::: exercise exr:var-fence {level=1 kind=computation}
A farmer has \qty{20}{m} of fence for a rectangular pen. (a) Use a multiplier to find the largest area. (b) Find $\lambda$, and check that it gives the extra area that one more metre of fence buys. (c) The pen is put against a long wall, so it needs fence on three sides only. Find the best pen now.
:::

::: exercise exr:var-power-line {level=2 kind=computation}
A power line hangs between two towers \qty{200}{m} apart and sags \qty{4.0}{m} at the middle. (a) Find $a$ of its catenary. (b) Find its length. (c) Find the sag of a parabola of the same length. (d) Engineers use the parabola for lines like this. Why does it serve them so well here, and not for the chain of @ex:var-chain?
:::

::: exercise exr:var-short-chain {level=2 kind=computation}
A chain \qty{1.2}{m} long hangs from two nails \qty{1.0}{m} apart at the same height. (a) Find $a$ and the sag. (b) Find the sag of a parabola of the same length. (c) Compare the difference, relative to the sag, with that for the chain of @ex:var-chain, and explain it.
:::

::: exercise exr:var-loop-tension {level=2 kind=computation}
In the thread loop of @fig:var-loop, the tension is $2\gamma r$. (a) Check this by a force balance on half the loop. (b) A thin thread breaks under \qty{5.0}{mN}. Find how long a loop of it must be for a soap film of $\gamma = \qty{0.025}{N/m}$ to break it. (c) Why does the loop take its circle at once when the film inside breaks, whatever its shape before?
:::
