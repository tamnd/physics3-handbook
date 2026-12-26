---
title: Pressure from molecules
---

Why does a gas push on a wall at all? The gas laws cannot say. They describe a gas from the outside, with a gauge, a ruler and a thermometer. In 1738 Daniel Bernoulli proposed an answer: the push is the hits of countless small particles. In 1857 Rudolf Clausius turned the idea into a calculation [@clausius1857]. The **kinetic theory of gases** explains the properties of a gas from the motion of its molecules and the laws of mechanics. This section uses it to find the pressure.

## The model

Nobody can follow each molecule of a gas. So the kinetic theory starts from a simple model of the gas, with five assumptions:

1. The gas is a large number $N$ of identical molecules, each of mass $m$.
2. The molecules are small beside the spaces between them.
3. Between hits a molecule feels no force, and moves in a straight line at a fixed speed.
4. A molecule bounces off a wall elastically, like a ball off a hard floor, so its speed is the same after the hit.
5. The molecules move in all directions alike, and the gas is the same in every part of the box.

Each assumption is a guess about what molecules are like, and the end of this section asks how good each one is. One thing is left out on purpose: the weight of the molecules. In a box \qty{1}{m} high, it changes the pressure of the air from the bottom to the top by about one part in 9000.

## One molecule in a box

Start with the simplest case. Put one molecule in a cubic box of side $L$, with its edges along the axes $x$, $y$ and $z$ (@fig:gas-box). Its velocity has the components $v_x$, $v_y$ and $v_z$. Watch the wall on the right, at $x = L$. The molecule hits it and bounces. The wall pushes along $x$, so the hit reverses $v_x$ and leaves $v_y$ and $v_z$ as they were. The momentum of the molecule along $x$ goes from $m v_x$ to $-m v_x$, a change of $-2 m v_x$. By Newton's third law, the molecule gives the wall the momentum $2 m v_x$.

::: figure fig:gas-box {fig=t1-02-box width=1 interactive=gas-box}
(a) One molecule in a cubic box of side $L$. At the wall on the right its component $v_x$ is reversed, and $v_y$ is not; the wall receives the momentum $2 m v_x$. Between two hits on that wall, the molecule crosses the box and back, a path of $2L$ along $x$. (b) Many molecules in the same box, moving in all directions.
:::

How soon does it come back? The molecule crosses to the left wall and returns. The hits on the other four walls do not change its motion along $x$. So between two hits on the right wall, it covers $2L$ along $x$ at the speed $|v_x|$. That takes the time $2L/|v_x|$. Over a long time, the wall receives the momentum $2 m |v_x|$ once in each such time, so the mean force on it is
$$ F = \frac{2 m |v_x|}{2L/|v_x|} = \frac{m v_x^2}{L} . $$ {#eq:gas-one-force}

This force is not a steady push. Each hit lasts a short time, and between hits the wall feels nothing. The mean force is the momentum per unit time, like the force of hail on a roof.

::: example ex:gas-one-molecule (One molecule of nitrogen)
A molecule of nitrogen of mass \qty{4.65e-26}{kg} moves in a box of side \qty{0.10}{m} with $v_x = \qty{500}{m/s}$. Find the momentum given to the right wall at each hit, the time between hits, and the mean force.

*Solve.* Each hit gives $2 m v_x = 2 \times \qty{4.65e-26}{kg} \times \qty{500}{m/s} = \qty{4.65e-23}{kg m/s}$. The time between hits is $2L/v_x = \qty{0.20}{m} / \qty{500}{m/s} = \qty{4.0e-4}{s}$. By @eq:gas-one-force the mean force is
$$ F = \frac{\qty{4.65e-26}{kg} \times (\qty{500}{m/s})^2}{\qty{0.10}{m}} = \qty{1.16e-19}{N} . $$
*Check.* The momentum per hit divided by the time between hits is $\qty{4.65e-23}{kg m/s} / \qty{4.0e-4}{s} = \qty{1.16e-19}{N}$, the same. A box of air of this size holds $2.5 \times 10^{22}$ molecules. Together they give the right order for the force of the air, \qty{1000}{N} on a wall of $\qty{0.01}{m^2}$.
:::

## Many molecules

One molecule gives a tiny force, but a gas has a great many. So fill the box with $N$ molecules. Each one gives the wall the mean force of @eq:gas-one-force with its own $v_x$, so the total force is
$$ F = \frac{m}{L} \left( v_{x1}^2 + v_{x2}^2 + \dots + v_{xN}^2 \right) = \frac{N m \overline{v_x^2}}{L} , $$
where $\overline{v_x^2}$ is the mean of $v_x^2$ over the molecules. Mind the order: square first, then take the mean. The mean of $v_x$ itself is zero, since as many molecules move left as right. The mean of its square is not.

The pressure is the force divided by the area $L^2$ of the wall, and $L^3$ is the volume $V$:
$$ p = \frac{N m \overline{v_x^2}}{V} . $$
We would rather have the speed than one of its components. The speed $v$ of a molecule has $v^2 = v_x^2 + v_y^2 + v_z^2$, and so $\overline{v^2} = \overline{v_x^2} + \overline{v_y^2} + \overline{v_z^2}$. By assumption 5, no direction is special. So the three means are equal, and $\overline{v_x^2} = \tfrac13 \overline{v^2}$. Then
$$ pV = \tfrac13 N m \overline{v^2} . $$ {#eq:gas-kinetic-pressure}
This is the result of Clausius. Read it in words. The pressure times the volume is two thirds of the total kinetic energy $\tfrac12 N m \overline{v^2}$ of the molecules moving from place to place.

But the derivation ignored the hits of the molecules on one another. Do they spoil it? No. A hit between two molecules conserves their momentum. In a gas in equilibrium, each kind of motion that one hit removes, another hit makes again. The shape of the box does not matter either. The cube only made the sums easy.

The density of the gas is $\rho = N m / V$, so @eq:gas-kinetic-pressure is also $p = \tfrac13 \rho \overline{v^2}$. This form is useful, because a gauge and a scale give the pressure and the density. The mean square speed of the molecules then follows, without our seeing a single molecule.

::: example ex:gas-air-speed (The speed of the molecules of the air)
The air at \qty{20}{°C} and \qty{101.3}{kPa} has the density \qty{1.204}{kg/m^3}. Find $\sqrt{\overline{v^2}}$ for its molecules.

*Solve.* From $p = \tfrac13 \rho \overline{v^2}$,
$$ \sqrt{\overline{v^2}} = \sqrt{\frac{3p}{\rho}} = \sqrt{\frac{3 \times \qty{101300}{Pa}}{\qty{1.204}{kg/m^3}}} = \qty{502}{m/s} . $$
*Check.* The units: a pascal is a newton on a square metre, or $\mathrm{kg/(m.s^2)}$, and divided by $\mathrm{kg/m^3}$ it gives $\mathrm{m^2/s^2}$. The speed is that of a fast jet plane, and larger than the speed of sound in the same air, \qty{343}{m/s}. Why are the two so close? The next section finds out.
:::

## The force on a wall in time

Hail drums on a roof, but the air makes no sound on a window. How steady is the force of many hits? At each instant, a different set of molecules is hitting the wall. In the air of a room, about $2.9 \times 10^{23}$ molecules hit each square centimetre of a wall in each second. In any short time, the number of hits on an area is close to its mean. So the force is steady to many digits. In a thin gas, or on a small area, it comes as separate spikes (@fig:gas-wall-force). The pressure is the mean of the force over a time much longer than the time between hits.

::: figure fig:gas-wall-force {fig=t1-02-wall-force width=1 interactive=gas-wall-hits}
The force on a small part of a wall against time, from a simulation of molecules with random times of arrival and random speeds. (a) A thin gas: separate spikes, one for each hit, with long gaps. (b) A gas 100 times as dense. The spikes run together, and the force stays close to its mean (dashed line), which is the pressure times the area.
:::

The same counting explains the noise of a sensitive gauge at a low pressure, where the hits are few. It also explains why a speck of dust in the air jiggles. The speck is hit from all sides. But on a small grain, the hits from the left and the right do not cancel at each instant. Robert Brown saw this motion of small grains in 1827. In 1905 Albert Einstein used it to count molecules.

## How good is the model?

A model is only as good as its assumptions. Each one fails somewhere, and where it fails, the ideal-gas law fails too.

- *The molecules are small.* A molecule of nitrogen is about \qty{0.37}{nm} across. In the air of a room, the molecules fill a fraction $6.6 \times 10^{-4}$ of the volume. The gap between neighbours is about ten times their size. At a pressure 100 times larger, they fill 7 % of the volume, and the gas resists squeezing more than the law says.
- *No forces between hits.* Molecules attract one another weakly when they are a few diameters apart. The pull matters little while the molecules are fast and far apart. Near the point where the gas condenses, it matters, and it lowers the pressure below that of the law. For nitrogen at room temperature, the pull and the size nearly cancel up to 100 times the pressure of the air. Chapter 13 takes up real gases.
- *Elastic hits on the wall.* A real wall is made of atoms that shake. A molecule may stick to it for a moment and leave in a new direction, with a new speed. But when the wall and the gas are at one temperature, the wall sends back as many molecules of each speed as it receives. On average, the hits are then as good as elastic.
- *Many molecules.* In a thin gas the hits are few, and the force comes as spikes. The pressure is then a mean over time.
- *Newton's laws.* The model also assumes, without saying so, that the molecules obey classical mechanics. They do, because they are heavy and far apart. For helium near absolute zero this fails, and quantum physics takes over (Q1).

::: simulation sim:gas-gasbox (A gas of hard discs, hit by hit) {sim=gasbox}
The program `sims/T1/gasbox` tests the first assumption. It follows 400 hard discs that fly about in a square box. Between two hits each disc runs along a straight line. So the program works out the time of the next hit, goes there at once and gives the two discs their new velocities. It needs no time step. In a plane the ideal-gas law reads $pA = N k_\mathrm{B} T$. Here $p$ is the force on each unit of length of the walls. The area $A$ is the part of the box that the centres of the discs can reach. When the discs cover 0.25 % of the box, the pushes on the walls give $pA/(N k_\mathrm{B} T) = 1.005$, so the law holds to half a percent. When they cover 5.1 %, the ratio is 1.109, and at 21 % it is 1.579. Discs that need room of their own hit the walls more often than points would. Choose the number of discs with the flag `-n`, the length of the run with `-time` and the directions at the start with `-seed`. Chapter 14 uses the same program for the speeds.
:::

Where the model holds, @eq:gas-kinetic-pressure ties the pressure to the motion of the molecules. The ideal-gas law ties the same pressure to the temperature. So the temperature must tell us something about the motion. The next section finds what.

::: check chk:gas-kinetic-pressure
1. A molecule hits a wall along the normal at \qty{400}{m/s} and bounces back at the same speed. Its mass is \qty{5.3e-26}{kg}. Find the momentum given to the wall.
2. In @eq:gas-one-force, the box is made twice as long along $x$. What happens to the mean force from one molecule? Why?
3. Three molecules have $v_x$ of $+300$, $-300$ and \qty{+600}{m/s}. Find the mean of $v_x$ and the mean of $v_x^2$.
4. The density of a gas doubles at the same mean square speed of its molecules. What happens to its pressure?
:::
