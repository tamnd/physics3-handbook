---
title: Line and surface integrals
---

::: figure fig:lsi-opening {fig=f3-07-opening width=1}
Two routes up one hill. (a) A round model hill, \qty{120}{m} high, as grey shading with contour lines every \qty{20}{m}. The steep route (ink) goes straight from the foot S to the top T. The easy route (accent) winds round the hill one and a quarter times. (b) The work of gravity on a walker of \qty{70}{kg}, summed step by step, against the distance walked. Both routes end at the same value, $-mgH_0 = \qty{-82.4}{kJ}$.
:::

You climb a hill of \qty{120}{m} with a heavy pack. One path goes straight up the steep side, \qty{0.81}{km} long. The other winds round the hill on an easy slope and is \qty{3.31}{km} long. The easy path tires you less per step, and you walk four times as far. Which path costs more work against gravity? And what about the work of friction in your boots, or the work of a wind that always blows from the west?

@fig:lsi-opening b answers the first question. On each step, gravity does the work $-mg$ times the rise of the step, and the rises add up to the height of the hill on both paths. So the total work of gravity is the same, \qty{-82.4}{kJ} for a walker of \qty{70}{kg}, on both paths. The steep path gives that work in a short distance with a large force along the path, and the easy path gives it over a long distance with a small force. Friction is different: it acts against each step, and the longer path costs more. The question "does the work depend on the path?" splits the forces of physics into two kinds.

The tool is the line integral: cut a path into small steps, take the dot product of the force with each step, and add. This chapter builds it, computes it along paths given by formulas, and shows that for a force from a potential the line integral is the drop of the potential energy between the ends. It gives a test for such a field, and it shows a field that passes the test on each small patch and still fails round a loop. The same sum round a closed loop is the circulation, which measures how a flow turns. Then the chapter adds the products over a surface in place of a path. The flux of a field through a surface measures how much of it goes through, as the water through a net or the rain through an umbrella.

Math 3.0 gives the proofs. Curves and their parameters are in math3:N2, Chapter 3, line integrals and fields with a potential in Chapter 12, and surface integrals in Chapter 14. Here each integral comes from a walker, a river, a wire or a charge. In @sec:lsi-paths-data you take a line integral of measured data. The data come from a simulated walk up Núi Bà Đen, with the fixes of a GPS and the readings of a barometer, on the real heights of the hill. In the lab you climb a hill twice with the barometer of a phone, by the steps and by a long path. You test that the work of gravity does not depend on the route.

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
Two fields in the plane, each with the circle of radius 1 round the origin, run anticlockwise from the point A. (a) The swirl $\mathbf{F} = -y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}}$. (b) The source $\mathbf{F} = x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}}$.
:::

Before you read on, write down your answers to these questions about @fig:lsi-predict. A small bead goes once round each circle, from A back to A, pushed by the field. Is the total work of the field positive, negative or zero in (a), and in (b)? Does your answer change if the bead goes round clockwise? A student says that the work round any closed loop is zero, because the bead ends where it started. Is the student right? @sec:lsi-circulation gives the answers, and @exr:lsi-predict-check asks you to check them with numbers.
