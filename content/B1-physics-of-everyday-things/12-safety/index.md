---
title: Safety
---

::: figure fig:saf-opening {fig=b1-12-opening width=1}
A crash test: a 2018 Toyota Camry hits a rigid concrete wall at $\qty{57.09}{km/h}$, NHTSA test 10146 [@nhtsa10146]. (a) Five frames drawn to scale from the measured motion of the cabin: at contact, and 20, 40, 60 and $\qty{74}{ms}$ later. The front crushes by $\qty{0.74}{m}$, and the cabin stops at $\qty{74}{ms}$. (b) The deceleration of the cabin and of the chest of the dummy in the driver's seat, in units of $g$. The chest starts later, stops later and peaks at about 39 $g$.
:::

A car drives into a concrete wall at $\qty{57}{km/h}$. Fast cameras film it, and accelerometers record the car and the two dummies inside it. In $\qty{74}{ms}$, less than the blink of an eye, the car stops. Its front folds up by $\qty{0.74}{m}$, and the cabin behind it hardly changes shape. The dummy in the driver's seat moves forward against the belt and the airbag, and stops about $\qty{14}{ms}$ after the car. Its head never hits anything hard. The tests of the car rated the risk to that head by a number, 140, against a limit of 700 [@mga2017camry]. @fig:saf-opening shows the crash.

The crash lasted the same time for the car and for the dummy, near a tenth of a second. What changed the outcome was the distance. The car stopped from $\qty{57}{km/h}$ in $\qty{0.74}{m}$, and the dummy in about a metre. A head that hits a wall with no helmet stops in a few millimetres. So the question of this chapter is: why does a helmet work, when it adds only a few centimetres?

The answer runs through the whole chapter. The force that stops a body is its kinetic energy divided by the distance it stops in. Stretch the distance, and the force falls in the same ratio. We start with the distance that a car needs to stop before anything is hit, and why it grows as the square of the speed. Then we stop the car in a wall, and see how a crumple zone, a belt and an airbag stretch the stop. Then we stop a head, and see how a few centimetres of foam turn hundreds of $g$ into about a hundred. Last we stop a body that falls, and then look at many crashes at once, to see how the speed sets the risk of death.

## Goals

After this chapter you can:

- compute a stopping distance from the reaction time and the braking deceleration, and explain why it grows as the square of the speed;
- find how fast a car hits an obstacle when it starts a little faster, and explain why the impact speed grows so fast;
- use the impulse (M1) and the work to explain how a crumple zone lowers the force on a car: the same change of momentum over a longer distance;
- read the measured pulse of a crash test, find its mean and peak deceleration, and follow the belted dummy inside the car;
- explain a helmet as a layer of foam that crushes, and find the peak deceleration of a head with and without it;
- compute the head injury criterion of a pulse, and read the measured HIC of a crash test;
- find the mean force of a landing from its height and stop, and explain how bent knees, a roll and soft ground help;
- read the risk curve of pedestrians with its ranges of confidence, and explain why a sample of the worst crashes overstates the risk;
- use the power model to estimate how the deaths on a road change with its mean speed;
- test pads that crush under a falling egg, and predict the highest safe drop from the measured force.

## Are you ready?

This chapter uses the equations of constant acceleration, the theorem of impulse and momentum, the kinetic energy and the work. Try the questions. If an answer is wrong, read again the place named after the question.

::: check chk:saf-ready
1. A car at $\qty{14}{m/s}$ brakes at $\qty{7.0}{m/s^2}$ to rest. How far does it go while it brakes? (M1, @eq:const-a-speed)
2. A car of $\qty{1500}{kg}$ goes from $\qty{15}{m/s}$ to rest in $\qty{0.10}{s}$. What is the impulse on it, and the mean force? (M1, @der:impulse-momentum)
3. What is the kinetic energy of a person of $\qty{70}{kg}$ at $\qty{50}{km/h}$? (M1, @def:kinetic-energy)
4. A ball falls from rest through $\qty{1.5}{m}$. What is its speed at the ground, without air? (M1, @ex:fall-speed)
:::

## Predict

Two cars drive side by side down a street, one at $\qty{50}{km/h}$ and one at $\qty{60}{km/h}$. A child steps out ahead, and both drivers brake at the same moment. The car at $\qty{50}{km/h}$ stops a step in front of the child. Before you read on, write down a guess: how fast is the other car going when it reaches the child? Near $\qty{10}{km/h}$, near $\qty{25}{km/h}$, or more than $\qty{40}{km/h}$? Make a second guess. A bicycle helmet has foam about $\qty{3}{cm}$ thick. In a fall onto a road, the foam lowers the peak force on the head. Is it by about 2 times, about 3 times or about 20 times? @sec:saf-stopping answers the first question, and @sec:saf-helmets the second.
