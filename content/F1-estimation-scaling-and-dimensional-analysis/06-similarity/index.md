---
title: Similarity and models
---

::: figure fig:smy-opening {fig=f1-06-opening width=1}
A container ship and its model in a towing tank, drawn to the same length. The model moves at the speed that gives the waves along its hull the same shape as the waves along the ship. Not to scale between the two rows.
:::

Before a shipyard builds a container ship 300 m long, it tests a model of the hull in a towing tank. A carriage on rails pulls the model through still water and measures the force on it. The model is 6.0 m long, 50 times shorter than the ship, and the ship will sail at 12 m/s. How fast must the model move? How does the force on the model give the power of the ship? And why is the answer never exact?

Chapter 5 showed that a law of physics is a relation between dimensionless groups. This chapter uses that fact to build models. A model and the full-size body behave in the same way when all their groups have the same values. For a ship the groups are the Reynolds number, which compares inertia with viscosity, and the Froude number, which compares inertia with gravity. A small model in water cannot match the two at once. Since the 1870s, towing tanks have used the method of William Froude, which splits the drag into two parts, one for each group.

The same groups apply to living things. A bacterium and a swimmer move through the same water, but their Reynolds numbers differ by a factor of more than $10^{10}$. People change from a walk to a run at about one value of the Froude number, on the Earth and in tests with somewhat less gravity. On the Moon the rule fails, and the failure shows a quantity that the list left out. A boat with eight rowers is faster than a boat with one, and a model of one line of algebra gives the factor.

This chapter uses the pi theorem of Chapter 5 and the speed of the waves on water of Chapter 4. M5 Fluid Mechanics gives the equations of the flows that the models copy. Math 3.0 gives the power functions and their graphs on log axes in math3:N1.

## Goals

After this chapter you can:

- state the three kinds of similarity, and the law of similarity with its conditions;
- find the Reynolds number and the Froude number of a flow, and say which force wins;
- find the speed of a model for the same Froude number or the same Reynolds number, and say why a model in water cannot have both;
- carry the drag of a model of a ship to the full size with Froude's method;
- predict how the speed of a rowing boat grows with the number of rowers, and test the prediction on the world best times;
- measure the terminal speed of nested paper cases, and find how it grows with their number.

## Are you ready?

This chapter uses the groups of Chapter 5 and powers with fractions. Try the questions. If an answer is wrong, read @sec:bpi-choosing again, and the part of math3:N1 on powers.

::: check chk:smy-ready
1. Write the dimension of $\eta/\rho$, the viscosity of a fluid over its density.
2. Show that $v^{2}/(gL)$ is a dimensionless group, where $v$ is a speed, $g$ an acceleration and $L$ a length.
3. Find $50^{1/2}$, $50^{3/2}$ and $8^{1/9}$.
:::

## Predict

A model of the ship is 50 times shorter than the ship. Must it move faster than the ship, at the same speed, or slower? By what factor? Write your guess. @sec:smy-model-tests gives the answer.
