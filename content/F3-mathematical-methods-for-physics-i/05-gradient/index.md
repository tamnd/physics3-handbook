---
title: Fields and the gradient
---

::: figure fig:grd-opening {fig=f3-05-opening width=1}
(a) A model of the temperature in a room of \qty{5.0}{m} by \qty{4.0}{m}, at the height of a table, as a thermal camera on the ceiling would see it. A heater stands at the left wall and a window fills the middle of the right wall. Darker grey is warmer, and the thin lines join points of equal temperature, one degree apart, with some of their values in °C. The small arrows show which way the heat flows and how fast, and the accent line follows one path of the heat from the heater to the window. The thick arrow shows the flow at the point D, near the door. (b) The temperature along the middle of the room, from the heater to the window.
:::

Put a cold pan on a hot stove, and heat flows from the stove into the pan. With two bodies the direction is easy: from the hot one to the cold one. A room in winter is harder. It has a heater at one wall and a window in the other, and no single "cold body". Each point of the air has its own temperature: about \qty{27}{°C} next to the heater, about \qty{13}{°C} at the glass of the window, and near \qty{19}{°C} in the middle of the room. Which way does the heat flow at the point D near the door, and how fast?

@fig:grd-opening a answers with a picture. The temperature is a number at each point of the room. A map of it looks like the map of a hill, with the heater as the top and the window as a valley. The heat at each point flows the way that the temperature falls fastest, as water runs down the steepest way on a hill. So the heat does not go straight to the window: at D it flows almost along the wall of the door. It crosses the lines of equal temperature, at a right angle to them, and it flows fastest where the lines are closest together. Now draw an arrow that points the way of the fastest rise, with a length equal to the rate of that rise. This arrow is the gradient of the temperature, and heat flows the opposite way, down the gradient.

A quantity with a value at each point of space is a field. The temperature of a room, the pressure of the air and the height of the ground are fields with one number at each point. The wind, the current of a river and the pull of gravity are fields with an arrow at each point. In this chapter you learn to draw both kinds, as contour maps or as arrows and field lines, and to read them. You then build the gradient from the slopes along the axes. With it you find the rate of change along any path, for a hiker or a drone. Last, you find a force from its potential energy, as minus a gradient. The weight of a stone and the pull of a spring point down the steepest slope of their energy, and still air is pushed down the slope of its pressure.

Math 3.0 gives the proofs. Partial derivatives are in math3:N2, Chapter 4, the chain rule in Chapter 5, and the gradient and the level sets of a function in Chapters 4 and 8. Here each field comes from a room, a hill, a river or the air. In @sec:grd-maps you compute the gradient of a real mountain from the heights that a radar on the Space Shuttle measured. In the lab you carry a phone up a stairwell and read its barometer on each floor, and the gradient of the pressure gives you the density of the air.

## Goals

After this chapter you can:

- describe a temperature, a pressure or a height as a scalar field, draw it as a contour map, and find its partial derivatives;
- describe a wind, a current or a force as a vector field, and draw it as arrows and as field lines;
- compute the gradient of a field and read it: its direction is the steepest rise, its length is the rate of that rise, and it crosses the contour lines at a right angle;
- compute a directional derivative and the rate of change along a path;
- find a force as minus the gradient of its potential energy;
- compute the gradient of a grid of measured heights, with an estimate of its error;
- measure the pressure gradient of the air in a stairwell with the barometer of a phone, and find the density of the air.

## Are you ready?

This chapter uses vectors and the dot product from Chapter 1, the derivative and the central difference from Chapter 2, and the ideas of potential energy and pressure from school physics (S15). Try the questions. If an answer is wrong, read the part of the chapter or of S15 that the question names.

::: check chk:grd-ready
1. Find the derivative of $f(x) = 3x^2 - 2x$ at $x = 2$, and the derivative of $e^{-x^2}$. (Chapter 2, derivatives)
2. The vectors $\mathbf{a} = 3\hat{\mathbf{x}} + 4\hat{\mathbf{y}}$ and $\mathbf{b} = \hat{\mathbf{x}}$ are given. Find the length of $\mathbf{a}$, the dot product $\mathbf{a} \cdot \mathbf{b}$ and the angle between them. (Chapter 1, the dot product)
3. Find the unit vector in the direction of $\mathbf{a} = 3\hat{\mathbf{x}} + 4\hat{\mathbf{y}}$. (Chapter 1, unit vectors)
4. A ball of mass \qty{0.50}{kg} is lifted by \qty{2.0}{m}. Find the change of its potential energy. (S15, potential energy)
5. A force of \qty{50}{N} pushes on an area of \qty{0.010}{m^2}. Find the pressure. (S15, pressure)
:::

## Predict

::: figure fig:grd-predict {fig=f3-05-predict width=0.8}
A contour map of a hill, with contour lines every \qty{20}{m} of height. The points A, B and C are on the hill, and the arrows at A show three directions: along the contour line, straight across it, and at an angle to it.
:::

Before you read on, write down your answers to these questions about @fig:grd-predict. At which of the three points is the ground steepest, and at which is it least steep? You pour water on the ground at A. Which of the three arrows does it start to follow? A student says that the ground is steepest at the highest point, because the height is largest there. Is the student right? @sec:grd-gradient gives the answers, and @exr:grd-predict-check asks you to check them with numbers.
