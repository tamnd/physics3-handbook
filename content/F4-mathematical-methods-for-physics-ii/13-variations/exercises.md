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
An ant walks on a can of radius \qty{3.3}{cm} and height \qty{11.5}{cm}, from a point on the bottom rim to the opposite point on the top rim (@fig:var-exr-can). (a) Describe a path on the side of the can by its height $z(\theta)$ against the angle round the can. Write its length as a functional, and show that the stationary path has $z'$ constant, a helix. (b) Find its length. (c) Compare it with the path straight up and then across the lid, and with the path half round the bottom rim and then straight up. (d) Explain the helix by cutting the side of the can along a line and laying it flat.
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

## Light takes the quickest path

::: exercise exr:var-pool-torch {level=1 kind=computation}
A torch lies on the bottom of a pool \qty{1.5}{m} deep, with $n = 1.333$ for the water. (a) It shines up at $30^\circ$ from the upright line. Where does the beam meet the surface, and at what angle does it leave into the air? (b) Repeat for $45^\circ$. (c) Beyond what angle does no light leave? (d) Find the radius of the circle on the surface, above the torch, through which all the light that leaves must pass.
:::

::: exercise exr:var-round-mirror {level=2 kind=derivation}
A round mirror of radius $R = \qty{1.0}{m}$ has two points $A$ and $B$ on a diameter, each $d = \qty{0.50}{m}$ from the centre, on opposite sides (@fig:var-exr-mirror). Light goes from $A$ to a point $P$ of the mirror and on to $B$. Let $\varphi$ be the angle of $P$ from the line $AB$, seen from the centre. (a) Show that the length of the path is $\sqrt{R^2 + d^2 - 2Rd\cos\varphi} + \sqrt{R^2 + d^2 + 2Rd\cos\varphi}$. (b) Find where it is stationary, and its values there. (c) Show that the path through $P$ at $\varphi = 90^\circ$ obeys the law of reflection, and that its length is a maximum among its neighbours. (d) Explain in words why Fermat's principle must say stationary and not least.
:::

::: figure fig:var-exr-mirror {fig=f4-13-exr-mirror width=0.6}
A round mirror of radius \qty{1.0}{m} with $A$ and $B$ on a diameter, \qty{0.50}{m} from the centre on either side. The path through the top point $P$ (accent), at $\varphi = 90^\circ$, is \qty{2.236}{m} long and obeys the law of reflection. A neighbouring path through a point at $\varphi = 60^\circ$ (ink) is shorter, \qty{2.189}{m}. The dashed ellipse with foci $A$ and $B$ through $P$ lies outside the mirror on either side of $P$.
:::

::: exercise exr:var-bernoulli-layers {level=2 kind=computation}
(a) Put $n$ in proportion to $1/\sqrt{y}$ in @eq:var-ray-layers, and show that it gives @eq:var-brach-first. (b) Follow Johann Bernoulli. Cut the depth from the start of the race to the lowest point of its cycloid, $2R = \qty{1.034}{m}$, into $N$ layers, and give each layer the speed $\sqrt{2gy}$ at its middle. Write a program that follows a ray from layer to layer with $\sin\theta/v$ the same in all, and finds the value of $\sin\theta/v$ for which the ray ends at $x = \pi R$. (c) Find the time for $N = 8$, $64$ and $512$, and compare it with $\pi\sqrt{R/g} = \qty{0.721}{s}$. (d) Why is the time of the layers too short?
:::

::: exercise exr:var-crouch {level=1 kind=computation}
In the mirage of @fig:var-mirage, (a) show that the angle of the ray that grazes the road, $\sqrt{2\Delta n}$, does not depend on the thickness of the hot layer. (b) A child whose eyes are \qty{0.50}{m} up looks along the same road. Where does the wet patch begin for the child? (c) Why does the patch come nearer when you crouch?
:::

::: exercise exr:var-horizon {level=3 kind=computation}
The air bends nearly level rays all over the Earth, not only over a hot road. At the ground take $p = \qty{101.3}{kPa}$ and $T = \qty{288}{K}$. The temperature falls by \qty{6.5}{K} for each kilometre up. The pressure falls as $\mathrm{d}p/\mathrm{d}y = -pg/(R_\text{s}T)$, with $R_\text{s} = \qty{287}{J/(kg K)}$, and $n - 1 = 2.93\times 10^{-4}\times(p/\qty{101.3}{kPa})(\qty{273}{K}/T)$. (a) Find $\mathrm{d}n/\mathrm{d}y$ at the ground. (b) Show from @eq:var-ray-layers that a level ray bends with the radius $n/|\mathrm{d}n/\mathrm{d}y|$, and find it. Compare it with the radius of the Earth, \qty{6371}{km}. (c) A ray that bends with the Earth lets you see a little beyond the geometric horizon. Find the distance to the horizon from an eye \qty{1.7}{m} up, without the bending and with it, by treating the bending as a larger Earth.
:::

## A look at Hamilton's principle

::: exercise exr:var-small-swings {level=2 kind=computation}
For small swings take $1 - \cos\theta \approx \theta^2/2$ in @eq:var-action. (a) Find the Euler-Lagrange equation and its solution with $\theta = 0$ at $t = 0$ and $\theta = 0.50$ at $t = \qty{0.40}{s}$, for $\ell = \qty{1.00}{m}$. Compare its speed at $t = 0$ with the \qty{1.64}{rad/s} of the full pendulum. (b) Find the action of the steady turning $\theta = 0.50\,t/t_1$ in closed form, and compare it with the \qty{30.21}{mJ.s} of @sec:var-action. (c) Integrate $\dot\theta^2$ by parts on the true motion to show that its action is $\tfrac12 m\ell^2\theta_1\dot\theta(t_1)$, and evaluate it.
:::

::: exercise exr:var-angular-momentum {level=1 kind=derivation}
A body moves in a plane under a force toward a fixed centre, with the Lagrangian $L = \tfrac12 m(\dot r^2 + r^2\dot\varphi^2) - U(r)$ in polar coordinates. (a) Which first integral of @sec:var-euler-lagrange applies to $\varphi$, and what does it give? (b) Which applies to the time, and what does it give? (c) A comet is \qty{1.0}{au} from the Sun at its nearest, moving at \qty{40}{km/s} at right angles to the line to the Sun. How fast does it move at right angles to that line when it is \qty{4.0}{au} away?
:::

## Lab: the marble race

::: exercise exr:var-groove {level=2 kind=derivation}
In a channel narrower than itself, a marble touches the two walls and rolls about the line through the two points of contact (@fig:var-exr-groove). (a) The line is the distance $r_\text{c}$ below the centre of a marble of radius $r$. Show that the kinetic energy is $\tfrac12 mv^2\bigl(1 + \tfrac25 r^2/r_\text{c}^2\bigr)$. (b) Find $r_\text{c}$ for a channel with flat walls at $90^\circ$ to each other. (c) Find the times on the two tracks of the lab in such a channel, and their ratio.
:::

::: figure fig:var-exr-groove {fig=f4-13-exr-groove width=0.7}
A marble of radius $r$ in two channels, cut across. (a) In a round channel wider than itself it touches along the bottom and rolls on its full radius. (b) In a channel with flat walls at $90^\circ$ it touches both walls and rolls about the line through the two contacts, $r_\text{c} = r/\sqrt 2$ below its centre (accent).
:::

::: exercise exr:var-marble-drag {level=2 kind=estimation}
Check that air does not slow the marble of the lab. (a) A glass marble \qty{16}{mm} across has the density \qty{2500}{kg/m^3}. Find its mass and its weight. (b) Find its fastest speed on the cycloid, rolling, at the depth $2R = \qty{41.4}{cm}$. (c) The drag on a ball is $\tfrac12\rho C_\text{d}Av^2$, with $\rho = \qty{1.2}{kg/m^3}$ and $C_\text{d} \approx 0.47$. Compare the largest drag with the weight. (d) Estimate the share of the energy that drag takes on the ramp, and say whether it can explain a time \qty{3}{\%} too long.
:::
