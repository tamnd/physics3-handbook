---
title: Exercises
---

## The opening

::: exercise exr:grn-predict-check {level=1 kind=computation}
Go back to @fig:grn-predict and to your prediction. The cord is \qty{1.20}{m} long with the tension \qty{6.0}{N}, A is at \qty{30}{cm}, B at the middle, and the bag weighs \qty{50}{g}. (a) Use @eq:grn-string to find the dip at B with the bag at A. (b) Find the dip at A with the bag at B. (c) Find the dip under the bag in each case. (d) The two shapes differ, but one pair of numbers agrees. Which rule of the chapter says it must?
:::

## The point load

::: exercise exr:grn-two-bags {level=1 kind=computation}
The cord of @fig:grn-opening, \qty{1.20}{m} long with the tension \qty{6.0}{N}, carries a bag of \qty{50}{g} at \qty{30}{cm} and a bag of \qty{100}{g} at \qty{90}{cm}. (a) Find the dip under each bag and at the middle as a sum of two tents. (b) Find the slopes of the three straight pieces. (c) Check that the upward pulls of the cord at the two posts carry the two weights. (d) Are the slopes small enough for the model?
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
The cord of @fig:grn-opening is tied to a post at $x = 0$. At $x = L = \qty{1.20}{m}$ it is tied to a light ring that slides without friction on a smooth upright pole (@fig:grn-exr-free-end). The tension is \qty{6.0}{N}. (a) The pole can push the ring only sideways. Why must the cord be level at the ring, $u'(L) = 0$? (b) Use the recipe with $u_1 = x$ and $u_2 = 1$ to show that $G = x_</F_\mathrm{T}$. (c) Find the dip under a bag of \qty{50}{g} at \qty{30}{cm} and at \qty{90}{cm}, and at the ring in each case. (d) Is this $G$ symmetric?
:::

::: figure fig:grn-exr-free-end {fig=f4-11-exr-free-end width=0.8}
The cord of @exr:grn-free-end, tied to a post on the left and to a ring that slides on a smooth pole on the right. Under a bag at $x'$ the cord runs straight down from the post to the bag, and then level to the ring (accent). The dip is drawn ten times deeper than it is.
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
(a) Integrate @eq:grn-surface-charge over the sheet, in rings of radius $s$ and width $\mathrm{d}s$, and show that the total is $-q$. (b) Show that the share within $s$ is $1 - z_0/\sqrt{s^2 + z_0^2}$. (c) Within what radius lies \qty{90}{\%} of it? (d) The total does not depend on $z_0$. Use Gauss's law on a large box round the charge and the sheet to say why.
:::

::: exercise exr:grn-corner {level=3 kind=computation}
Two grounded sheets of metal meet at a right angle along the $z$ axis, and fill the planes $x = 0$, $y \ge 0$ and $y = 0$, $x \ge 0$. A charge $q = \qty{1.0}{nC}$ sits at $(a, a, 0)$ with $a = \qty{1.0}{cm}$ (@fig:grn-exr-corner). (a) Show that three images, $-q$ at $(-a, a, 0)$, $-q$ at $(a, -a, 0)$ and $+q$ at $(-a, -a, 0)$, make the potential zero on both sheets. (b) Find the force on $q$, its size and its direction. (c) Compare it with the force from one sheet at the distance $a$. (d) For which angles between two sheets does a finite set of images work?
:::

::: figure fig:grn-exr-corner {fig=f4-11-exr-corner width=0.8}
The corner of @exr:grn-corner, seen along the line where the two sheets meet. The charge $q$ sits at $(a, a)$ in the corner (accent), and the three images, $-q$, $-q$ and $+q$, sit at its mirror points in the other three quarters (dashed circles).
:::

## Spreading and travelling

::: exercise exr:grn-heat-peak {level=1 kind=computation}
Take the copper rod of @ex:grn-iron, \qty{4.0}{mm} across, touched with \qty{10}{J}. (a) Use @eq:grn-heat-peak to find when a sensor at \qty{4.5}{cm} is warmest, and by how much. (b) The rod is now aluminium of the same size, with $k = \qty{237}{W/(m.K)}$, $\rho = \qty{2700}{kg/m^3}$ and $c_p = \qty{897}{J/(kg.K)}$. Find the peak at \qty{3}{cm}. (c) Aluminium conducts heat worse than copper, yet the sensor gets warmer. Why?
:::

::: exercise exr:grn-lasting-source {level=2 kind=derivation}
The soldering iron of @ex:grn-iron is held on the copper rod and feeds it a steady $P = \qty{1.0}{W}$ from $t = 0$. (a) Write the source as $q = P\,\delta(x)\,\Theta(t)$ and use @eq:grn-heat-response to show that the rise under the iron is $T(0, t) = (P/\rho c_pA)\sqrt{t/(\pi D)}$. (b) Find it after \qty{10}{s} and after \qty{60}{s}. (c) By this formula the rise grows without end. What stops it in a real rod?
:::

::: exercise exr:grn-thunder {level=1 kind=estimation}
Lightning flashes, and the thunder comes \qty{3.0}{s} later. (a) How far away was the strike? How long did its light take? (b) A rule says: count the seconds and divide by three to get kilometres. Check it. (c) By @eq:grn-retarded, how many decibels weaker is the thunder of a strike \qty{3}{km} away than one \qty{1}{km} away, if the air took nothing out?
:::

::: exercise exr:grn-flick {level=2 kind=computation}
The flick of @fig:grn-flick, \qty{2.0}{mN s} at \qty{30}{cm}, is given to the cord of @fig:grn-opening between its posts, with $c = \qty{31.6}{m/s}$. (a) Add an image flick of $-\qty{2.0}{mN s}$ at $-\qty{30}{cm}$, behind the left post, and show that the sum of the two steps of @eq:grn-wave-1d keeps the cord still at $x = 0$ at every time. (b) Find the shape of the cord at \qty{15}{ms}. (c) Until what time does this pair of steps describe the whole cord?
:::

::: exercise exr:grn-pop-wall {level=2 kind=computation}
The balloon of @ex:grn-pop pops \qty{2.0}{m} from a phone. Both stand \qty{1.0}{m} from a hard wall, which reflects all the sound. (a) The sound at a hard wall makes the air there move along the wall only, which an image of the balloon behind the wall, of the same sign, gives. Where is the image? (b) When does the echo arrive, and how long after the direct pop? (c) How high is the echo next to the direct pop? (d) Why does the image of a charge in front of a grounded sheet have the opposite sign, and the image of the balloon the same sign?
:::

## Green's functions from modes

::: exercise exr:grn-mode-sum {level=2 kind=derivation}
(a) Put $x = x' = L/2$ into @eq:grn-modes. Compare with the tent at the middle, $G = L/4$, and show that $1 + 1/3^2 + 1/5^2 + \dots = \pi^2/8$. (b) How many terms of this sum are needed to reach \qty{99}{\%} of it? (c) The sum for the cord under its own weight, @eq:grn-sag, has terms that fall as $1/n^3$. Why do the terms of a smooth load fall faster than those of a bag?
:::

::: exercise exr:grn-shake-node {level=3 kind=derivation}
The shaker of @ex:grn-shaker runs at $2f_1$, so that $k = 2\pi/L$. (a) Use @eq:grn-modes-omega to show that the swing of the middle is $(F_0/F_\mathrm{T})(2L/\pi^2)\sum 1/(n^2 - 4)$, summed over odd $n$. (b) Show that this sum is zero. (c) The shaker pushes all the time, yet the point it pushes does not move. What work does it do, and why can the cord swing on without it?
:::

## Lab: a cord under loads

::: exercise exr:grn-lab-tension {level=1 kind=computation}
In the lab a bag of \qty{50}{g} at the middle of a cord \qty{1.20}{m} long dips it by \qty{21}{mm}. (a) Find the tension from @eq:grn-lab-tension. (b) Predict the dip under the bag when it hangs at \qty{30}{cm}, and the dip at the middle then. (c) The dip of \qty{21}{mm} is read to \qty{1}{mm}. How well is the tension known?
:::
