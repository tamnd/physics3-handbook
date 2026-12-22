---
title: First-order differential equations
---

Pour a mug of coffee, put a thermometer in it, and read it every few minutes. In a room at \qty{20}{°C} it may show \qty{80}{°C} at the start and \qty{60}{°C} ten minutes later (@fig:fod-opening). When will it be at \qty{40}{°C}, cool enough to drink in one go? A straight line through the two readings says ten more minutes. The coffee takes longer, because it cools slower and slower: the hotter it is than the room, the faster it loses heat, and as it nears the room its loss dies away.

::: figure fig:fod-opening {fig=f3-12-opening width=1}
(a) A mug of coffee with a probe thermometer in a room at \qty{20}{°C}. (b) Its temperature against the time: the readings \qty{80}{°C} at the start and \qty{60}{°C} after ten minutes (dots), and the curve of Newton's law of cooling through them, which falls toward the room (dashed) and meets \qty{40}{°C} (dotted) at \qty{27.1}{min}.
:::

That sentence is a rule for a rate. It says how fast the temperature changes at each moment, given the temperature at that moment, and it says nothing directly about the temperature at a later time. An equation of this kind, which ties a quantity to its own first derivative, is a first-order differential equation. Many laws of physics come in this form: a sample of radon decays at a rate in proportion to the radon left, the air gets thinner with height at a rate in proportion to its own pressure, a capacitor charges at a rate set by the voltage still missing, and a falling coffee filter speeds up at a rate set by the drag it does not yet have.

This chapter turns such rules into functions of the time. It starts with the rule and its picture, a field of slopes, and asks when the rule fixes one solution. Then it solves the two kinds of equation that cover most of physics at this level, the separable and the linear, and it reads the time constant and the half-life from them. Drag on a falling body needs a separable equation with a square in it. When no formula exists, a computer steps along the slopes, and the chapter measures how the error of those steps shrinks with their length. The last parts ask where Newton's rule fails (@sec:fod-limits) and measure the time constant of a real mug in your kitchen (@lab:fod-cooling-mug).

Math 3.0 gives the proofs. Differential equations of first order are in math3:N1, Chapter 17, and math3:N4, Chapter 1; existence and uniqueness of the solution in math3:N4, Chapter 3; and numerical methods in math3:N1, Chapter 13, and math3:C1. Here each method starts from a rule of physics and ends with a number that you can check, by putting the solution back into its equation.

## Goals

After this chapter you can:

- write a first-order equation from a physical rule of rate, for cooling, decay, the pressure of the air, charging and drag;
- draw the direction field of an equation, and say when one solution passes through each point;
- solve separable and linear first-order equations, and check each solution by putting it back;
- read the time constant from an equation and from a curve, and use the half-life;
- find the terminal speed of a falling body and the time it takes to reach it;
- solve an equation by Euler's method and by the improved Euler method, and show how their errors fall with the step;
- say when Newton's law of cooling fails, and measure the time constant of a mug with its uncertainty from a log plot and its residuals.

## Are you ready?

This chapter uses the derivatives and the exponential function of Chapter 2 and the integrals of Chapter 3. Try the questions. If an answer is wrong, read the part that the question names.

::: check chk:fod-ready
1. Differentiate $T(t) = 20 + 60\,e^{-t/\tau}$ with respect to $t$, where $\tau$ is a constant. (@sec:ser-rates)
2. Solve $e^{-x} = 1/3$ for $x$. (@sec:ser-taylor)
3. Find $\int_1^3 \mathrm{d}x/x$. (@sec:itg-techniques)
4. Estimate $e^{-0.1}$ from the tangent line of $e^{-x}$ at $x = 0$, @eq:ser-tangent-line, and compare with the value $0.904837$. (@sec:ser-taylor)
5. A quantity falls as $N = N_0\,e^{-t/\tau}$ with $\tau = \qty{3.0}{s}$. At what time is $N = N_0/2$? (@ex:itg-mean-life)
:::

## Predict

::: figure fig:fod-predict {fig=f3-12-predict width=0.8}
The two readings of the mug, \qty{80}{°C} at the start and \qty{60}{°C} after ten minutes, in a room at \qty{20}{°C} (dashed). The straight line through them reaches \qty{40}{°C} at twenty minutes. What does the thermometer show then?
:::

Before you read on, write down your answer to this question about @fig:fod-predict. The coffee lost \qty{20}{°C} in the first ten minutes. Will it be above \qty{40}{°C}, at \qty{40}{°C} or below \qty{40}{°C} at twenty minutes? And will it ever reach the \qty{20}{°C} of the room? @sec:fod-separable gives the answer, and @exr:fod-predict-check asks you to compute it.
