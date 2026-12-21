---
title: Multiple integrals
---

::: figure fig:mul-opening {fig=f3-04-opening width=1}
(a) A disc and a ring of the same mass $M$ and the same radius $R$ roll from rest down a slope of $10^\circ$. When the disc has rolled \qty{2.00}{m}, after \qty{1.88}{s}, the ring has rolled \qty{1.50}{m}. (b) Where the mass sits: the mass in a thin ring of radius $r$ and width $\mathrm{d}r$, divided by $M\,\mathrm{d}r/R$, against $r/R$. For the disc it grows in proportion to $r$ (solid line); for the ring all of it is at $r = R$ (accent bar).
:::

Put a coin and a ring of the same mass and the same size on a tilted book, and let them go together. The coin wins. Try it with a full can of soup and an empty tin, or with a solid disc of wood and a hoop cut from the same board: the solid body always arrives first. @fig:mul-opening shows the race on a slope of $10^\circ$. When the disc reaches the end, \qty{2.00}{m} down, the ring has rolled only \qty{1.50}{m}, three quarters of the way. The two bodies have the same mass, the same radius and the same weight down the slope. The only difference is where their mass sits.

A rolling body has to start turning as well as moving. The resistance to turning is the moment of inertia, $I = \int r^2\,\mathrm{d}m$, the sum of each piece of mass times the square of its distance from the axis. In a ring all the mass is at the rim, at the distance $R$, so $I = MR^2$ with no work at all. In a uniform disc the mass is spread over a surface, and each small piece has its own distance from the axis. To add the pieces, you need an integral over an area: a double integral. The answer, about the axis through the centre at a right angle to the disc, is $I = \tfrac12 MR^2$, half that of the ring, and @sec:mul-cylindrical-spherical shows that this half sets the result of the race.

This chapter extends the integrals of Chapter 3 from a line to a surface and to a solid. The method stays the same: cut the body into small elements, write the mass of one element, and add. What is new is the shape of the element. On a flat plate in $x$ and $y$ it is a small rectangle, and its area is $\mathrm{d}x\,\mathrm{d}y$. On a disc it is a small piece of a ring, and its area is $r\,\mathrm{d}r\,\mathrm{d}\varphi$. In a ball it is a small piece of a shell, and its volume is $r^2\sin\theta\,\mathrm{d}r\,\mathrm{d}\theta\,\mathrm{d}\varphi$. Each of these factors, $r$ and $r^2\sin\theta$, comes from a picture of the element, and @sec:mul-jacobian finds them all from one rule.

The chapter ends inside the Earth. Seismic waves give the density of the Earth at each depth, from \qty{1020}{kg/m^3} in the ocean to more than \qty{13000}{kg/m^3} at the centre. A triple integral over that profile gives the mass of the Earth to 0.02 percent, and its moment of inertia, $0.3308\,MR^2$. A uniform ball would have $0.4\,MR^2$. The slow turning of the axis of the Earth and the orbits of satellites give $0.3307\,MR^2$ by a different route. The agreement tells you that the mass of the Earth is packed towards its centre, in a dense core.

The mathematics behind the chapter is in Math 3.0. Multiple integrals and Fubini's theorem are in math3:N2, Chapter 10, the change of variables in Chapter 11, and the determinant of partial derivatives in Chapter 4. Here each integral starts from a body with a mass. In the lab, you cut a shape from cardboard, hang it from three holes, and compare the point where the three plumb lines cross with a double integral done on squared paper.

## Goals

After this chapter you can:

- set up a double or a triple integral for a mass, a centre of mass or a moment of inertia, and draw the element that it adds;
- choose the order of integration, and find limits that depend on the outer variable;
- choose the coordinates that fit the symmetry of a body: Cartesian, polar, cylindrical or spherical;
- derive the factors $r$, $s$ and $r^2\sin\theta$ of the elements from their sides, and the factor of any change of coordinates from a determinant;
- compute the mass and the moment of inertia of the Earth from its density profile, and read the measured value $0.3307\,MR^2$;
- find the centre of mass of a cardboard shape by hanging it, and compare it with a double integral.

## Are you ready?

This chapter uses the integrals of one variable of Chapter 3, the cross product of Chapter 1, and the areas and volumes of school geometry. Try the questions. If an answer is wrong, read the part of the chapter or of school mathematics that the question names.

::: check chk:mul-ready
1. Find $\int_0^1 x^4\,\mathrm{d}x$ and $\int_0^\pi \sin\theta\,\mathrm{d}\theta$. (school calculus)
2. Find $\int_0^1 x\,e^{-x^2}\,\mathrm{d}x$ with the substitution $u = x^2$. (Chapter 3)
3. A rod \qty{2.0}{m} long has a mass per length that grows evenly from \qty{1.0}{kg/m} at one end to \qty{3.0}{kg/m} at the other. Find its mass, and the distance of its centre of mass from the light end. (Chapter 3)
4. A mass of \qty{0.20}{kg} sits \qty{0.50}{m} from an axis, and a mass of \qty{0.30}{kg} sits \qty{0.20}{m} from it. Find the moment of inertia of the pair, the sum of $m r^2$. (school physics, rotation)
5. Find the area of a right triangle with legs \qty{0.20}{m} and \qty{0.10}{m}, and the volume of a cone with a base of radius \qty{0.10}{m} and a height of \qty{0.30}{m}. (school geometry)
6. Two edges of a parallelogram are $(3, 0, 0)$ and $(1, 2, 0)$, in metres. Find its area with the cross product. (Chapter 1)
:::

## Predict

::: figure fig:mul-predict {fig=f3-04-predict width=1}
Four bodies of the same mass and the same radius at the top of one slope: a ring, a disc, a thin spherical shell and a solid ball. They are released together and roll without slipping.
:::

Before you read on, write down your answers to these questions about @fig:mul-predict. In what order do the four bodies reach the bottom? Does the ball beat the disc, and does the shell beat the ring? If the ring had twice the mass of the others, would it arrive sooner? If the disc had twice the radius, would it arrive later? @sec:mul-cylindrical-spherical gives the answers.
