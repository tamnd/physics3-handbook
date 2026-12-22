---
title: Line and surface integrals
---

::: figure fig:lsi-opening {fig=f3-07-opening width=1}
Two routes up one hill. (a) A round model hill, \qty{120}{m} high, as grey shading with contour lines every \qty{20}{m}. The steep route (ink) goes straight from the foot S to the top T. The easy route (accent) winds round the hill one and a quarter times. (b) The work of gravity on a walker of \qty{70}{kg}, summed step by step, against the distance walked. Both routes end at the same value, $-mgH_0 = \qty{-82.4}{kJ}$.
:::

You climb a hill of \qty{120}{m} with a heavy pack. One path goes straight up the steep side, \qty{0.81}{km} long. The other winds round the hill on an easy slope and is \qty{3.31}{km} long. The easy path tires you less per step, but you walk four times as far. Which path costs more work against gravity? And which costs more work against the friction in your boots?

@fig:lsi-opening b answers the first question. On each step, gravity does the work $-mg$ times the rise of the step. On both paths the rises add up to the height of the hill. So the total work of gravity is the same: \qty{-82.4}{kJ} for a walker of \qty{70}{kg}. On the steep path a large part of the weight pulls you back, but only for a short distance. On the easy path a small part pulls you back for a long distance. Friction is different. It acts against every step, and the longer path costs more. So there are two kinds of force: with some the work depends on the path, and with others it does not.

The tool is the line integral: cut a path into small steps, take the dot product of the force with each step, and add. You first compute it along paths given by formulas. For a force from a potential you need no path at all: the line integral is the drop of the potential energy between the ends. A short test tells you whether a field has a potential. One field passes the test at every point where it is defined, and still its integral round a loop is not zero. The same sum round a closed loop is the circulation, which measures how a flow turns. Then you add the products over a surface in place of a path. This sum is the flux of the field. It tells you how much of the field goes through, like the water through a net or the rain onto an umbrella.

Math 3.0 gives the proofs. Curves and their parameters are in math3:N2, Chapter 3, line integrals and fields with a potential in Chapter 12, and surface integrals in Chapter 14. Here each integral comes from a walker, a river, a wire or a charge. In @sec:lsi-paths-data the path is a list of points instead of a formula. You follow a simulated walk on the real heights of Núi Bà Đen, with GPS fixes and the readings of a barometer. In the lab you climb a hill twice with the barometer of a phone, by the steps and by a long path. You test whether the work of gravity depends on the route.

## Goals

After this chapter you can:

- compute the work of a force along a path, as a sum of small steps and as a line integral along a path given by a parameter;
- say when the work depends on the path, find the potential of a field with a potential, and use the drop of the potential to find the work;
- test a field in the plane for a potential, and explain why the test can fail round a hole;
- compute the circulation of a field round a loop, and read it as the turning of a flow;
- compute the flux of a field through a flat or a curved surface, with the right sign of the normal;
- use the area elements of a cylinder and a sphere, and find the flux of a point charge through a closed surface;
- compute the length and the work along a track of measured points, and estimate the error that the noise of the points adds.

## Are you ready?

This chapter uses the dot product from Chapter 1, the integral from Chapter 3, the area elements of curved coordinates from Chapter 4, and the gradient and the force from a potential from Chapter 5. Try the questions. If an answer is wrong, read the part of the chapter that the question names.

::: check chk:lsi-ready
1. A force $\mathbf{F} = (\qty{3.0}{N})\,\hat{\mathbf{x}} + (\qty{4.0}{N})\,\hat{\mathbf{y}}$ moves a body by $\Delta\mathbf{r} = (\qty{2.0}{m})\,\hat{\mathbf{x}} - (\qty{1.0}{m})\,\hat{\mathbf{y}}$. Find the work. (Chapter 1, the dot product)
2. Find $\int_0^1 (3t^2 + 2t)\,\mathrm{d}t$ and $\int_0^{2\pi} \sin^2 t\,\mathrm{d}t$. (Chapter 3, integrals)
3. Write the area element of a disc in polar coordinates, and use it to find the area of a disc of radius $a$. (Chapter 4, polar coordinates)
4. Find the gradient of $\varphi = x^2 y$ at the point $(1, 2)$. (Chapter 5, the gradient)
5. A force is $\mathbf{F} = -\nabla U$ with $U = \tfrac12 k (x^2 + y^2)$. Which way does it point at the point $(x, y)$? (Chapter 5, force from a potential)
:::

## Predict

::: figure fig:lsi-predict {fig=f3-07-predict width=1}
Two fields in the plane, each with the circle of radius 1 round the origin, run counterclockwise from the point A. (a) The swirl $\mathbf{F} = -y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}}$. (b) The source $\mathbf{F} = x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}}$.
:::

Before you read on, write down your answers to these questions about @fig:lsi-predict. A small bead goes once round each circle, from A back to A, while the field pushes on it. Is the total work of the field positive, negative or zero in (a), and in (b)? Does your answer change if the bead goes round clockwise? A student says that the work round any closed loop is zero, because the bead ends where it started. Is the student right? @sec:lsi-circulation gives the answers, and @exr:lsi-predict-check asks you to check them with numbers.
