---
title: Exercises
---

## The opening

::: exercise exr:grn-predict-check {level=1 kind=computation}
Go back to @fig:grn-predict and to your prediction. The cord is \qty{1.20}{m} long with the tension \qty{6.0}{N}, A is at \qty{30}{cm}, B at the middle, and the bag weighs \qty{50}{g}. (a) Use @eq:grn-string to find the dip at B with the bag at A. (b) Find the dip at A with the bag at B. (c) Find the dip under the bag in each case. (d) The two shapes differ, but one pair of numbers agrees. Which rule of the chapter says it must?
:::

## The point load

::: exercise exr:grn-two-bags {level=1 kind=computation}
The cord of @fig:grn-opening, \qty{1.20}{m} long with the tension \qty{6.0}{N}, carries a bag of \qty{50}{g} at \qty{30}{cm} and a bag of \qty{100}{g} at \qty{90}{cm}. (a) Find the dip under each bag and at the middle as a sum of two tents. (b) Find the slopes of the three straight pieces. (c) Check that the upward pulls of the cord at the two nails carry the two weights. (d) Are the slopes small enough for the model?
:::

::: exercise exr:grn-slackline {level=1 kind=estimation}
A slackline is \qty{15}{m} long between two trees. A walker of \qty{70}{kg} stands at its middle, and the line there is \qty{1.0}{m} below the line between the anchors. (a) Use @eq:grn-tent-depth to estimate the tension. (b) What is the slope of the line next to the walker, and is the small slope of the model a fair guess? (c) Where along the line would the same walker make it sag only \qty{0.50}{m}, if the tension stayed the same?
:::

::: exercise exr:grn-washing-line {level=2 kind=computation}
A washing line is \qty{6.0}{m} long with the tension \qty{250}{N} (@fig:grn-exr-washing-line). A wet towel of \qty{1.2}{kg} hangs from one peg at \qty{1.5}{m}. A sheet of \qty{2.0}{kg} is pegged evenly along the line from \qty{3.0}{m} to \qty{5.0}{m}. (a) Write the dip as the sum of a tent and an integral, @eq:grn-string-response. (b) Find the dip under the towel and at \qty{4.0}{m}. (c) Where is the line straight, and where is it curved? (d) Find where the line is lowest and how low it is there.
:::

::: figure fig:grn-exr-washing-line {fig=f4-11-exr-washing-line width=0.8}
The washing line of @exr:grn-washing-line, \qty{6.0}{m} long, with the dip drawn ten times deeper than it is. A towel of \qty{1.2}{kg} hangs at \qty{1.5}{m}, and a sheet of \qty{2.0}{kg} is pegged along the line from \qty{3.0}{m} to \qty{5.0}{m} (accent).
:::

::: exercise exr:grn-kink-check {level=1 kind=derivation}
Take $G(x, x') = x_<(L - x_>)/L$ of @eq:grn-string. (a) Show that $G$ is zero at both ends for every $x'$ and is continuous at $x = x'$. (b) Show that $\partial G/\partial x$ drops by $1$ at $x = x'$. (c) Show that $\int_0^L G(x, x')\,\mathrm{d}x' = x(L - x)/2$, and so check @eq:grn-sag.
:::

## Building a Green's function

::: exercise exr:grn-recipe-string {level=1 kind=derivation}
(a) Use the recipe @eq:grn-recipe for $-u'' = f$ on $0 < x < L$ with $u(0) = u(L) = 0$, taking $u_1 = x$ and $u_2 = L - x$. (b) Do it again with $u_1 = 2x$ and $u_2 = 3(L - x)$. Show that $G$ does not change, and say why. (c) Use $G$ to solve $-u'' = 1$ and check the answer by putting it into the equation.
:::

::: exercise exr:grn-wire-end {level=2 kind=computation}
The heater of @ex:grn-wire is moved to \qty{5}{cm} from the left block. (a) Use @eq:grn-wire-green to find the rise under the heater and at \qty{25}{cm}. (b) The heat into a block is $kA$ times the slope of $\theta$ there. Find the power into each block. (c) How much of the \qty{0.20}{W} goes into the air? (d) Why does the far block get so little?
:::

::: exercise exr:grn-free-end {level=2 kind=computation}
The cord of @fig:grn-opening is tied to a nail at $x = 0$. At $x = L = \qty{1.20}{m}$ it is tied to a light ring that slides without friction on a smooth upright pole (@fig:grn-exr-free-end). The tension is \qty{6.0}{N}. (a) The pole can push the ring only sideways. Why must the cord be level at the ring, $u'(L) = 0$? (b) Use the recipe with $u_1 = x$ and $u_2 = 1$ to show that $G = x_</F_\mathrm{T}$. (c) Find the dip under a bag of \qty{50}{g} at \qty{30}{cm} and at \qty{90}{cm}, and at the ring in each case. (d) Is this $G$ symmetric?
:::

::: figure fig:grn-exr-free-end {fig=f4-11-exr-free-end width=0.8}
The cord of @exr:grn-free-end, tied to a nail on the left and to a ring that slides on a smooth pole on the right. Under a bag at $x'$ the cord runs straight down from the nail to the bag, and then level to the ring (accent). The dip is drawn ten times deeper than it is.
:::

## A response that waits

::: exercise exr:grn-causal-check {level=1 kind=derivation}
Take an oscillator with no damper, $m\ddot{x} + kx = F(t)$, at rest at the start. (a) Build its Green's function as in @sec:grn-oscillator: zero before $t'$, a free motion after it, continuous at $t'$, with the jump $1/m$ in its velocity. (b) Check your answer against @eq:grn-causal with $\gamma = 0$. (c) Is $G(t, t') = G(t', t)$? Why not?
:::

::: exercise exr:grn-ramp-period {level=2 kind=derivation}
The car corner of @ex:grn-car is fitted with no damper, so it bounces at $f_0 = \qty{1.2}{Hz}$, and its end sag is $F_0/k = \qty{3.70}{cm}$. The weight $F_0$ comes on steadily over the time $\tau$ (@fig:grn-exr-ramp). (a) Show that after the ramp $x(t) = (F_0/k)\bigl[1 - \bigl(\sin\omega_0t - \sin\omega_0(t - \tau)\bigr)/(\omega_0\tau)\bigr]$. (b) Show that the ring about the end sag has the amplitude $(F_0/k)\,\lvert\sin(\omega_0\tau/2)\rvert/(\omega_0\tau/2)$. (c) Find the deepest point for $\tau = \qty{0.2}{s}$ and for half a period. (d) Show that a ramp over a whole period, \qty{0.83}{s}, leaves no ring at all.
:::

::: figure fig:grn-exr-ramp {fig=f4-11-exr-ramp width=0.8}
The corner of @exr:grn-ramp-period with no damper, loaded steadily over a whole period, \qty{0.83}{s}. The load (dashed) rises to its end value, and the corner (accent) follows it with a wobble and comes to rest at the end sag \qty{3.70}{cm} just as the ramp ends.
:::

::: exercise exr:grn-laplace {level=2 kind=derivation}
(a) Find the Laplace transform of the Green's function @eq:grn-causal with $t' = 0$, and show that it is the transfer function $H(s) = 1/\bigl(m(s^2 + 2\gamma s + \omega_0^2)\bigr)$. (b) For the force $F_0\,t/\tau$ that keeps on growing, write $X(s)$. (c) Expand $H(s)$ to first order in $s$ and show that, long after the start, $x(t) \approx (F_0/k\tau)\,(t - 2\gamma/\omega_0^2)$. (d) The corner of @ex:grn-car then lags behind the load by a fixed time. Find it, and say why it gives the small overshoot of @fig:grn-overshoot even for a slow load.
:::

## The potential of any charge

::: exercise exr:grn-ball-check {level=1 kind=derivation}
(a) With $r = \sqrt{x^2 + y^2 + z^2}$, show that $\partial^2(1/r)/\partial x^2 = (3x^2 - r^2)/r^5$, and so that $\nabla^2(1/r) = 0$ for $r \ne 0$. (b) Show that the Green's function of the space above a grounded sheet, $\bigl(1/\lvert\mathbf{r} - \mathbf{r}'\rvert - 1/\lvert\mathbf{r} - \mathbf{r}'^*\rvert\bigr)/4\pi$, is symmetric in $\mathbf{r}$ and $\mathbf{r}'$. (c) Show that it is zero when $\mathbf{r}$ lies on the sheet.
:::

::: exercise exr:grn-surface-total {level=2 kind=computation}
(a) Integrate @eq:grn-surface-charge over the sheet, in rings of radius $s$ and width $\mathrm{d}s$, and show that the total is $-q$. (b) Show that the share within $s$ is $1 - z_0/\sqrt{s^2 + z_0^2}$. (c) Within what radius lies \qty{90}{\percent} of it? (d) The total does not depend on $z_0$. Use Gauss's law on a large box round the charge and the sheet to say why.
:::

::: exercise exr:grn-corner {level=3 kind=computation}
Two grounded sheets of metal meet at a right angle along the $z$ axis, and fill the planes $x = 0$, $y \ge 0$ and $y = 0$, $x \ge 0$. A charge $q = \qty{1.0}{nC}$ sits at $(a, a, 0)$ with $a = \qty{1.0}{cm}$ (@fig:grn-exr-corner). (a) Show that three images, $-q$ at $(-a, a, 0)$, $-q$ at $(a, -a, 0)$ and $+q$ at $(-a, -a, 0)$, make the potential zero on both sheets. (b) Find the force on $q$, its size and its direction. (c) Compare it with the force from one sheet at the distance $a$. (d) For which angles between two sheets does a finite set of images work?
:::

::: figure fig:grn-exr-corner {fig=f4-11-exr-corner width=0.8}
The corner of @exr:grn-corner, seen along the line where the two sheets meet. The charge $q$ sits at $(a, a)$ in the corner (accent), and the three images, $-q$, $-q$ and $+q$, sit at its mirror points in the other three quarters (dashed circles).
:::
