---
title: Eddy currents
---

Lay a thick sheet of aluminium on a slope and let a strong magnet slide down it. The magnet creeps, although it does not stick to aluminium. Here there is no coil and no wire. But Faraday's law holds for every closed path, also for a path inside a solid piece of metal. Where the flux through such a path changes, an emf acts round it, and in a conductor a current flows. So a piece of metal in a changing field, or a piece of metal that moves through a field, carries currents that go round in closed loops inside it. These are **eddy currents**, named after the whirls of water in a stream. By Lenz's law they oppose the change that makes them, and by the power $I^2R$ they heat the metal.

## Magnetic braking

Push a flat copper plate through the gap of a magnet, @fig:far-eddy-plate (a). Where the plate goes into the field, the flux through a loop in the plate grows, and a loop of current flows one way. Where the plate comes out of the field, the flux falls, and a loop of current flows the other way. Between the two loops, in the field, both currents flow across the plate in the same direction. This is the rod on rails of @sec:far-motional again: each strip of the plate in the field is a moving rod, and the metal round it closes the circuit. The field pushes on these currents against the motion of the plate, by @eq:far-rod-force.

::: figure fig:far-eddy-plate {fig=e1-10-eddy-plate width=1}
Eddy currents in a plate that moves through a field. (a) A copper plate moves to the right through a region of field into the page. Where it goes in, the flux through the plate grows and a loop of current flows counterclockwise. Where it comes out, a loop flows clockwise. In the field the two loops add, and the force $\mathbf{F}$ on the current points against $\mathbf{v}$. (b) The same plate with slots cut across it. The currents cannot go round, and the force is much smaller.
:::

The force grows in proportion to the speed, as in the rod on rails. It acts like the drag of a fluid at low speed (M1, Chapter 4), with no contact and no wear. The [brakes]{.idx key="eddy-current brake"} of many trains, roller coasters and exercise bikes use it. The same property makes it useless for holding a train at rest: at zero speed there is no force, so these vehicles also need a brake with friction.

::: estimate est:far-eddy-brake (The force on a plate in a magnet)
How large can the force be? In the field each charge in the plate feels the force $q\mathbf{v}\times\mathbf{B}$, which acts like an electric field of size $vB$. In a metal with the conductivity $\sigma$ (Chapter 6) it drives the current density $\sigma vB$, at most, if the current can close round without other resistance. Let the part of the plate in the field have the thickness $d$ and the area $\ell^2$. The force on the current in it is then at most $\sigma vB \times B \times d\ell^2$. Take a copper plate $\qty{2.0}{mm}$ thick in a gap of $\qty{4.0}{cm}$ by $\qty{4.0}{cm}$, with $B = \qty{0.50}{T}$, at $v = \qty{1.0}{m/s}$:
$$ \sigma vB^2d\ell^2 = \qty{5.8e7}{S/m} \times \qty{1.0}{m/s} \times (\qty{0.50}{T})^2 \times \qty{2.0e-3}{m} \times (\qty{4.0e-2}{m})^2 = \qty{46}{N} . $$
The true force is smaller, because the currents must close through the metal outside the field, where they meet resistance but feel no force. It is still of the order of ten newtons, the weight of a kilogram, from a small magnet and a thin plate. At high speed the force stops growing: the field of the eddy currents themselves pushes the field of the magnet out of the plate.
:::

Cut slots across the plate, @fig:far-eddy-plate(b), and the force almost vanishes. The emf is the same, but the loops of current must go round the slots through long, narrow paths, and the current is small. The cores of transformers and motors are made of thin sheets of iron, insulated from each other, for the same reason: a solid core would carry large eddy currents and get hot. @sec:far-transformer returns to them.

## A magnet in a pipe

Now we can answer the question of this chapter. A magnet that falls through a copper pipe changes the flux through each ring of the pipe as it passes. Below the magnet the flux through a ring grows, and above it the flux falls, so two rings of current flow in opposite directions, @fig:far-pipe-rings. By Lenz's law, the ring below pushes the magnet up and the ring above pulls it up. The force grows with the speed, so the magnet speeds up until the force equals its weight. Then it falls at a steady terminal speed $v_\text{t}$, and all the potential energy that it loses becomes heat in the pipe.

::: figure fig:far-pipe-rings {fig=e1-10-pipe-rings width=0.8 interactive=magnet-pipe}
A magnet of moment $\mu$ falls at the speed $v$ through a pipe of radius $a$ and wall thickness $w$. The flux through the ring of the pipe below the magnet grows, and the flux through the ring above it falls. The eddy currents in the two rings flow in opposite directions, and both push the magnet up. The current density is largest at the distance $a/2$ above and below the magnet, for a point magnet.
:::

How fast is the magnet? A scaling argument gives the form of the answer. Treat the magnet as a small current loop with the magnetic moment $\mu$, and the pipe as a stack of thin rings of radius $a$. @eq:bsv-dipole writes the moment as $m$; this chapter keeps $m$ for a mass. The field of the magnet at the wall is of the order of $\mu_0\mu/a^3$. A ring at the distance of about $a$ from the magnet sees its flux change at the rate of about $v \times \mu_0\mu/a^2$, so the induced field in the wall is of the order of $v\mu_0\mu/a^3$. The power per volume in a metal with the field $E$ is $\sigma E^2$ (Chapter 6), and the volume that matters is about $2\pi a \times a \times w$. In the steady fall this power equals the rate $Mgv$ at which gravity does work on the magnet of mass $M$:
$$ Mgv_\text{t} \sim \sigma\left(\frac{v_\text{t}\mu_0\mu}{a^3}\right)^2 a^2w , \qquad v_\text{t} \sim \frac{Mga^4}{\sigma w\mu_0^2\mu^2} . $$
The argument drops all the pure numbers. @exr:far-pipe-integral adds up the power of all the rings exactly, for a small magnet, and finds the factor $1024/45 \approx 23$ in front. [Levin]{.idx key="Levin, Yan"}, [da Silveira]{.idx key="da Silveira, Fernando L."} and [Rizzato]{.idx key="Rizzato, Felipe B."} give a model of this kind [@levin2006].

::: example ex:far-pipe-speed (A magnet in a copper pipe)
A cylinder magnet of neodymium, $\qty{10}{mm}$ across and $\qty{10}{mm}$ long, has the mass $M = \qty{5.9}{g}$ and the magnetic moment $\mu = \qty{0.80}{A m^2}$. It falls through a copper pipe of inner diameter $\qty{15}{mm}$ and wall thickness $w = \qty{1.0}{mm}$, so the middle of the wall is at $a = \qty{8.0}{mm}$. Copper for water pipes has the conductivity $\sigma = \qty{4.9e7}{S/m}$, a little less than pure copper. Estimate the terminal speed and the time to fall through $\qty{1.0}{m}$ of pipe.

With the factor of @exr:far-pipe-integral,
$$ v_\text{t} = \frac{1024}{45}\,\frac{Mga^4}{\sigma w\mu_0^2\mu^2} = \frac{1024}{45} \times \frac{\qty{5.9e-3}{kg} \times \const{g} \times (\qty{8.0e-3}{m})^4}{\qty{4.9e7}{S/m} \times \qty{1.0e-3}{m} \times (\const[4]{mu_0})^2 \times (\qty{0.80}{A m^2})^2} = \qty{0.11}{m/s} . $$
The magnet reaches this speed within a few millimetres, so it takes about $\qty{1.0}{m}/\qty{0.11}{m/s} \approx \qty{9}{s}$ to fall through the pipe. Through a plastic pipe it falls in $\qty{0.45}{s}$, twenty times faster. The model treats the magnet as a point, but this magnet is as long as the pipe is wide, so the estimate is good only to a factor of about two. The form of the answer is better than the number: the speed goes as $1/(\sigma w)$ for the same magnet and the same bore. The lab of this chapter tests this with a copper and an aluminium pipe.
:::

The terminal speed does not depend on the length of the pipe, and it is reached quickly. The time constant is the terminal speed divided by $g$, about $\qty{11}{ms}$ here (@fig:far-pipe-start), as for the falling loop of @exr:far-falling-loop. A strong magnet makes a small terminal speed, as $1/\mu^2$: the stronger the magnet, the larger the eddy currents and the slower the fall.

::: figure fig:far-pipe-start {fig=e1-10-pipe-start width=1}
The start of the fall of the magnet of @ex:far-pipe-speed in the copper pipe, from rest (computed). (a) The speed reaches 63 percent of $v_\text{t} = \qty{0.109}{m/s}$ after one time constant, $\tau = \qty{11}{ms}$, and 99 percent after $5\tau = \qty{56}{ms}$. The dashed line is a free fall. (b) The distance fallen. At $5\tau$ the magnet has fallen \qty{4.8}{mm}. After that it moves along the dashed line, \qty{11}{ms} behind a magnet that moves at $v_\text{t}$ from the start. In a fall of \qty{9}{s} through a pipe of \qty{1}{m}, this delay is about 0.1 percent.
:::

## Induction cooking and metal detectors

An [induction hob]{.idx} has a flat coil under a glass plate, @fig:far-hob. An alternating current of about $\qty{25}{kHz}$ in the coil makes a field that changes fast through the bottom of the pan. Eddy currents in the pan heat it directly, while the glass, which carries no current, stays cool except where the hot pan warms it. The pan must be of a metal in which the field and the currents are concentrated near the bottom: iron and most steels work well. Plain aluminium and copper pans heat poorly on most hobs, because their resistance is too small for the coil to deliver its power, unless the pan has an iron plate in its base.

::: figure fig:far-hob {fig=e1-10-hob width=1}
(a) An induction hob. A flat coil under the glass carries an alternating current. Its changing field goes through the base of the pan, and eddy currents go round in the base and heat it. (b) A metal detector. A coil sends a changing field into the ground. A piece of metal carries eddy currents, whose field makes an emf in a receiving coil.
:::

A [metal detector]{.idx} uses eddy currents to find metal, @fig:far-hob (b). A coil sends a changing field into the ground. A coin or a pipe in the ground carries eddy currents, and their field makes a small emf in a second coil, or changes the emf in the first one. The detectors at airports, the coin sorters of vending machines and the sensors that count cars at traffic lights work in the same way.

::: check chk:far-eddy
1. A copper pendulum swings through the gap of a magnet and stops after a few swings. Where does its energy go? What happens if it is made of plastic?
2. By what factor does the terminal speed of the magnet of @ex:far-pipe-speed change in a copper pipe with a wall twice as thick? Assume that the middle radius $a$ of the wall stays the same.
3. Why does an induction hob not heat a glass pan?
:::
