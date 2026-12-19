---
title: Problems
---

Take $g = \qty{9.81}{m/s^2}$. Give each answer with the number of significant figures of the data.

## Work and kinetic energy

::: exercise exr:force-at-angle {level=1 kind=computation}
You pull a suitcase \qty{40}{m} along a level floor with a strap at $35^\circ$ above the horizontal, as @fig:exr-force-at-angle shows. The tension in the strap is \qty{60}{N}, and the suitcase moves at constant velocity. (a) What work does the tension do? (b) What work does friction do? (c) What work do the weight and the normal force do?
:::

::: figure fig:exr-force-at-angle {fig=m1-06-exr-force-at-angle width=0.5}
A suitcase pulled along a level floor by a strap at $35^\circ$ (@exr:force-at-angle).
:::

::: exercise exr:bridge-throw {level=1 kind=computation}
You stand on a bridge \qty{20}{m} above a river and throw a stone at \qty{5.0}{m/s}. Ignore the air. (a) How fast does the stone hit the water if you throw it straight down? (b) How fast if you throw it straight up? (c) How fast if you throw it horizontally?
:::

::: exercise exr:spring-energy-ratio {level=1 kind=computation}
A spring stretched by \qty{2.0}{cm} stores \qty{0.10}{J}. (a) What is its spring constant? (b) How much energy does it store at \qty{6.0}{cm}? (c) How much work does your hand do to stretch it from \qty{2.0}{cm} to \qty{6.0}{cm}?
:::

::: exercise exr:stopping-distance {level=2 kind=context}
A driver needs \qty{1.0}{s} to react before the brakes act, and the brakes then give $\mu = 0.7$ on a dry road, as in @ex:braking-distance. (a) Find the stopping distance, the reaction distance plus the braking distance, at 30, 50 and \qty{100}{km/h}. (b) A child steps onto the road \qty{20}{m} ahead of the car. At \qty{30}{km/h}, does the car stop in time? At \qty{50}{km/h}, how fast does the car still move when it reaches the child?
:::

::: exercise exr:incline-work {level=2 kind=computation}
You push a crate of \qty{15}{kg} from rest \qty{3.0}{m} up a ramp at $25^\circ$ with a horizontal force of \qty{120}{N}, as @fig:exr-incline-work shows. The coefficient of kinetic friction is 0.20. Find the work of each force on the crate, the net work, and the speed of the crate after \qty{3.0}{m}.
:::

::: figure fig:exr-incline-work {fig=m1-06-exr-incline-work width=0.9}
(a) A crate pushed up a ramp by a horizontal force. (b) Its free-body diagram (@exr:incline-work).
:::

::: exercise exr:sprinter-energy {level=1 kind=estimation}
Estimate the kinetic energy of a sprinter of \qty{80}{kg} at a top speed of \qty{12}{m/s}. Give it in food calories too (\qty{1}{kcal} = \qty{4184}{J}). The muscles turn about one quarter of the food energy that they use into work. How much food energy goes into the speed? Compare it with a banana, about \qty{100}{kcal}.
:::

## Potential energy and conservation

::: exercise exr:block-spring-rough {level=2 kind=computation}
A block of \qty{0.50}{kg} is fixed to a spring with $k = \qty{80}{N/m}$, as @fig:exr-block-spring-rough shows. You compress the spring by \qty{0.20}{m} and release the block from rest. The coefficient of kinetic friction between the block and the floor is 0.30. (a) How fast does the block move when the spring passes its natural length? (b) How far beyond the natural length does the block go before it stops for an instant?
:::

::: figure fig:exr-block-spring-rough {fig=m1-06-exr-block-spring-rough width=0.5}
A block on a rough floor, fixed to a spring that is compressed by \qty{0.20}{m} (@exr:block-spring-rough).
:::

::: exercise exr:pendulum-peg {level=2 kind=derivation}
A pendulum of length $L$ is released from rest with its string horizontal. A peg P at the distance $d$ below the pivot catches the string when the bob passes the lowest point, as @fig:exr-pendulum-peg shows. The bob then moves on a circle of radius $r = L - d$ about the peg. Show that the bob goes around the peg with the string tight only if $d \ge \tfrac35 L$.
:::

::: figure fig:exr-pendulum-peg {fig=m1-06-exr-pendulum-peg width=0.5}
A pendulum released with its string horizontal; a peg P below the pivot catches the string (@exr:pendulum-peg).
:::

::: exercise exr:chain-off-table {level=2 kind=derivation}
A uniform chain of length $L = \qty{1.0}{m}$ lies on a smooth table, with a length $a = \qty{0.20}{m}$ hanging over the edge. You release it from rest. Find the speed of the chain when its last link leaves the table. Take the zero of $U_g$ at the top of the table, and find the potential energy of the hanging part from the height of its centre.
:::

::: exercise exr:coaster-friction-start {level=2 kind=context}
A designer plans a loop of radius $R = \qty{5.0}{m}$, as in @ex:loop-least-height and @fig:exr-coaster-friction-start. Measurements on a similar ride show that friction and the air take 10 percent of the energy $mgh$ of the start before the train reaches the top of the loop. Here $h$ is the height of the start above the bottom of the loop. What is the lowest start that keeps the train on the track at the top? How much higher is that than the frictionless answer? Real rides start higher still. Give one reason why.
:::

::: figure fig:exr-coaster-friction-start {fig=m1-06-exr-coaster-friction-start width=0.5}
A coaster train starts from rest at the height $h$ and runs through a loop of radius $R$ (@exr:coaster-friction-start).
:::

::: exercise exr:curl-free-potential {level=3 kind=derivation}
A force $\mathbf{F} = (F_x, F_y)$ acts in the whole plane, its parts have continuous derivatives, and $\partial F_y/\partial x = \partial F_x/\partial y$ everywhere. Show that the function
$$ U(x, y) = -\int_0^x F_x(s, 0)\,\mathrm{d}s - \int_0^y F_y(x, t)\,\mathrm{d}t $$
is a potential energy of $\mathbf{F}$: that $F_x = -\partial U/\partial x$ and $F_y = -\partial U/\partial y$. Then check your $U$ on $\mathbf{F}_1 = c\,(y, x)$ of @ex:loop-test.
:::

## Energy diagrams, power and systems

::: exercise exr:lift-power {level=1 kind=computation}
A lift raises a load of \qty{50}{kg} at a constant \qty{1.0}{m/s}. (a) What power does the cable give the load? (b) The motor has an efficiency of 70 percent. What electric power does it take? (c) How long does the lift need to raise the load by \qty{12}{m}, and how much electric energy does it use?
:::

::: exercise exr:read-energy-diagram {level=2 kind=computation}
A body of \qty{2.0}{kg} moves along the $x$ axis with the potential energy of @fig:exr-read-energy-diagram. (a) Name the equilibria and say which are stable, unstable or neutral. (b) The body starts at $x = \qty{4.5}{m}$ with $E = \qty{2.0}{J}$. Between which positions does it move, and what is its largest speed? (c) What is the least energy that lets a body at $x = \qty{4.5}{m}$ reach $x = \qty{7.5}{m}$? (d) A body with $E = \qty{3.5}{J}$ starts at $x = \qty{1.5}{m}$ and moves to the right. Describe its motion.
:::

::: figure fig:exr-read-energy-diagram {fig=m1-06-exr-read-energy-diagram width=0.8}
A potential energy $U(x)$ with two wells, a hill and a flat part on the right, and two energy lines (@exr:read-energy-diagram).
:::

::: exercise exr:quartic-well {level=2 kind=computation}
A body of mass $m = \qty{0.50}{kg}$ moves along a line with $U(x) = cx^4$, where $c = \qty{2.0}{J/m^4}$. (a) Find the turning points for $E = \qty{0.50}{J}$. (b) Put $x = Au$ in @eq:period-integral, where $A$ is the amplitude, and show that the period is proportional to $1/A$. (c) Can you use @eq:small-oscillation at $x = 0$? What happens to the period as the amplitude goes to zero?
:::

::: exercise exr:car-power-100 {level=2 kind=context}
A car of \qty{1500}{kg} drives at a constant \qty{100}{km/h} on a level road with no wind, as @fig:exr-car-power-100 shows. It has $C_\mathrm{D}A = \qty{0.65}{m^2}$, the air has $\rho = \qty{1.2}{kg/m^3}$, and the tyres have $C_\text{rr} = 0.010$. (a) Find the drag and the rolling resistance. (b) What power must the wheels give? (c) The engine turns 30 percent of the energy of its fuel into work at the wheels, and petrol gives about \qty{34}{MJ} for each litre that burns. How many litres does the car use for \qty{100}{km}? (d) By what factor does the power grow at \qty{130}{km/h}?
:::

::: figure fig:exr-car-power-100 {fig=m1-06-exr-car-power-100 width=0.6}
The free-body diagram of a car at constant velocity on a level road (@exr:car-power-100).
:::

::: exercise exr:small-oscillation-derivation {level=2 kind=derivation}
(a) A body moves along a line in a potential with a minimum at $x_0$. Use Taylor's theorem to write its equation of motion $m\ddot x = -U'(x)$ near $x_0$, and show that it is the equation of a spring to first order in $x - x_0$. (b) Find the angular frequency of small oscillations in $U(x) = -U_0/(1 + x^2/b^2)$. (c) A pendulum of length $L$ has $K = \tfrac12 mL^2\dot\theta^2$ and $U = mgL(1 - \cos\theta)$. Repeat the steps of (a) with $\theta$ in place of $x$, and show that $\omega = \sqrt{g/L}$.
:::

::: exercise exr:crash-pulse-data {level=2 kind=data}
Use the data of @lab:crash-pulse. (a) Find the time at which the speed of the cabin is zero, and the distance $x_\text{max}$ that it has moved by then. (b) Find the average acceleration of the cabin over that time, and over that distance, $v_0^2/(2x_\text{max})$. Give both in units of $g$, and say why they differ. (c) A belted driver moves \qty{0.20}{m} forward relative to the cabin before the belt and the airbag stop her. Find her average acceleration over her stopping distance. (d) A car with a crush zone half as long stops from the same speed. What happens to the average force?
:::

::: exercise exr:pendulum-period-amplitude {level=2 kind=computation}
The integral for the period of a pendulum in @sec:energy-diagrams has a zero in the denominator at $\theta_0$. (a) Show that the change of variable $\sin(\theta/2) = \sin(\theta_0/2)\sin\varphi$ turns it into
$$ T = 4\sqrt{\frac{L}{g}}\int_0^{\pi/2}\frac{\mathrm{d}\varphi}{\sqrt{1 - k^2\sin^2\varphi}} , \qquad k = \sin\frac{\theta_0}{2} , $$
which has no zero in the denominator for $\theta_0 < 180^\circ$. (b) Write a short program that computes $T/(2\pi\sqrt{L/g})$ by the trapezoid rule for $\theta_0 = 10^\circ, 30^\circ, 60^\circ, 90^\circ$ and $150^\circ$, and compare with @fig:quadrature-period. (c) At what amplitude is the period 1 percent longer than for small swings? (d) Compare your results with the series $T \approx 2\pi\sqrt{L/g}\,(1 + \theta_0^2/16)$.
:::

::: exercise exr:bead-hoop {level=3 kind=derivation}
A bead of mass $m$ slides without friction on a circular hoop of radius $R$. The hoop turns about its vertical diameter at the constant angular velocity $\Omega$, as @fig:exr-bead-hoop shows. Let $\theta$ be the angle of the bead from the bottom. Chapter 13 shows that the angle then changes as for a body with the kinetic energy $\tfrac12 mR^2\dot\theta^2$ in the potential energy
$$ U_\text{eff}(\theta) = mgR\,(1 - \cos\theta) - \tfrac12 m\Omega^2R^2\sin^2\theta . $$
(a) Find the equilibria. Show that the bottom $\theta = 0$ is stable only if $\Omega^2 < g/R$. (b) For $\Omega^2 > g/R$, show that the bead rests stably at $\cos\theta_0 = g/(\Omega^2 R)$. (c) Find the angular frequency of small oscillations about the bottom for $\Omega^2 < g/R$, and about $\theta_0$ for $\Omega^2 > g/R$. (d) Sketch $U_\text{eff}$ for $\Omega^2 = g/(2R)$ and $\Omega^2 = 2g/R$, and explain (a) and (b) from the shapes.
:::

::: figure fig:exr-bead-hoop {fig=m1-06-exr-bead-hoop width=0.8}
(a) A bead on a hoop that turns about its vertical diameter, with the forces on the bead: the weight $\mathbf{F}_g$ and the normal force $\mathbf{F}_N$ of the hoop. (b) The potential energy $U_\text{eff}(\theta)$ for a slow and for a fast hoop (@exr:bead-hoop).
:::
