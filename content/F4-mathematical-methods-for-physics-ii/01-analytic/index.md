---
title: Analytic functions
---

Water that flows along a floor and meets a wall must turn the corner. Close to the corner it slows down, and in the corner itself it stops. A metal plate that carries a charge has its strongest field at its edge, and the field lines crowd there (@fig:anf-opening). The two pictures look different, but each is a family of curves that fills the plane, and in each the curves of one kind cross the curves of the other kind at right angles. The streamlines of the corner are the curves $2xy = \text{const}$, and the field lines at the edge of the plate are parabolas. This chapter shows that both come from one source: a function of a complex variable.

::: figure fig:anf-opening {fig=f4-01-opening width=1}
(a) An ideal fluid flows into a right-angled corner between a floor and a wall. The streamlines are the hyperbolas $2xy = \text{const}$, one of them in the accent; the fluid comes down along the wall, turns and leaves along the floor, and it is at rest in the corner (dot). (b) The edge of a thin charged plate that lies along the negative $x$ axis. The equipotentials (dashed) and the field lines (with arrows) are two families of parabolas round the edge, and the field lines leave the plate closer together near the edge.
:::

F3 used the complex numbers $z = x + iy$ for oscillations: a rotating arrow whose shadow is the motion. Here a complex number is a point of the plane, and a function $w = f(z)$ moves each point to a new point. A function of this kind, with a derivative that is the same in every direction, is an *analytic function* (math3:N5). The requirement sounds weak, but it is strong: its real part and its imaginary part must each solve the Laplace equation of F3, and their level curves must cross at right angles. These are the two properties of a potential and its field lines in a region with no charge, or of the potential and the streamlines of a smooth flow. One analytic function gives both families at once.

This chapter first draws functions as maps of the plane and asks what a complex derivative must be (@sec:anf-maps, @sec:anf-derivative). Then it turns the derivative into the Cauchy-Riemann equations and finds the field of line charges with one formula, the complex potential (@sec:anf-potentials). The second half of the chapter builds flows of water round a cylinder (@sec:anf-flows), carries a solved field to a new shape with a conformal map (@sec:anf-conformal), finds the field at an edge and in a coaxial cable (@sec:anf-edges), and maps a potential on a sheet of pencil graphite (@lab:anf-graphite-potential).

Math 3.0 gives the proofs. Analytic functions, the Cauchy-Riemann equations and conformal maps are in math3:N5, the Laplace equation in the plane is in math3:N9, and the chain rule in two variables is in math3:N2. Here each result comes with a picture or a short argument, and each method ends with a number that you can check.

## Goals

After this chapter you can:

- draw a function of a complex variable as a map of a grid, for $z^2$, $1/z$ and $e^z$, and say where $\ln z$ and $\sqrt{z}$ need a cut;
- test a function with the Cauchy-Riemann equations, compute its complex derivative, and read the derivative as a turn and a stretch of a small square;
- show that the two parts of an analytic function solve the Laplace equation and cross at right angles, and use them as the potential and the field lines of a field in the plane;
- write the complex potential of line charges, and find the field from its derivative;
- write the complex potential of a uniform flow, a source, a vortex and the flow past a cylinder, and find the speed and the pressure from it;
- carry a solved field to a new shape with a conformal map, and find the field at an edge and the capacitance of a coaxial cable;
- map a potential on a sheet of graphite and compare it with the map $\ln z$.

## Are you ready?

This chapter uses the complex numbers of F3, Chapter 1, the partial derivatives and the gradient of F3, Chapter 5, and the Laplace operator of F3, Chapter 6. Try the questions. If an answer is wrong, read the part of F3 that the question names.

::: check chk:anf-ready
1. Write $-1 - i$ in the polar form $re^{i\theta}$ with $-\pi < \theta \le \pi$. (F3, Chapter 1, Complex numbers)
2. Compute $(2 + i)(1 - 3i)$, and write $1/(1 + i)$ in the form $a + ib$. (F3, Chapter 1, Complex numbers)
3. For $u = x^2 - y^2$, find $\partial u/\partial x$, $\partial u/\partial y$ and $\nabla^2 u$. (F3, Chapter 6, The Laplace operator)
4. Find the gradient of $\ln s$, where $s = \sqrt{x^2 + y^2}$ is the distance from the origin. (F3, Chapter 5, The gradient)
5. A point moves on the circle $(x, y) = (\cos t, \sin t)$. Find the rate $\mathrm{d}\phi/\mathrm{d}t$ of the function $\phi = xy$ along it. (F3, Chapter 5, The gradient)
:::

## Predict

::: figure fig:anf-predict {fig=f4-01-predict width=0.8}
(a) The line $x = 1$ of the $z$ plane (accent) and a small square of side $0.2$ centred on $z_0 = 1 + 0.5i$. (b) The $w$ plane, where the map $w = z^2$ sends them. The point $1$ stays where it is.
:::

Before you read on, write down your answer to this question about @fig:anf-predict. The map $w = z^2$ squares each point of the line $x = 1$. Is the image of the line a straight line, a circle or some other curve, and where does it cross the imaginary axis? And is the image of the small square still close to a square, or is it pulled out of shape? @ex:anf-square-line answers the first question, and @sec:anf-derivative answers the second.
