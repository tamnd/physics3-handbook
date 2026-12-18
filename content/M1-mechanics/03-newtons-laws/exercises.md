---
title: Problems
---

Take $g = \const[3]{g_n}$ and neglect the air unless a problem says otherwise. Draw a free-body diagram for each force problem before you write an equation.

## The first law and inertial frames

::: exercise exr:frames-inertial {level=1 kind=context}
For each frame below, estimate the size of its acceleration relative to the ground. Then say if the frame is inertial to 1 percent of $g$. (a) A train that brakes from \qty{30}{m/s} to rest in \qty{60}{s}. (b) A car on a roundabout of radius \qty{20}{m} at \qty{10}{m/s}. (c) An aircraft that cruises at a constant \qty{250}{m/s} on a straight course.
:::

::: exercise exr:air-track-limit {level=3 kind=data}
The 15 speeds of @fig:air-track-coast have times from \qty{0.1}{s} to \qty{2.9}{s} in steps of \qty{0.2}{s}, and each has a standard uncertainty of \qty{0.0071}{m/s}. Treat the speeds as independent. (a) Find the standard uncertainty of the slope of a straight line fitted to $v(t)$. (b) What is the largest friction force on a glider of \qty{0.20}{kg} that this record could hide, at two standard uncertainties? (c) How would you change the run to make this limit ten times smaller?
:::

## Force and mass

::: exercise exr:mass-comparison {level=1 kind=computation}
A spring at a set stretch gives a standard body of \qty{0.50}{kg} an acceleration of \qty{1.2}{m/s^2}. At the same stretch it gives a second body \qty{0.30}{m/s^2}. (a) What is the mass of the second body? (b) The two bodies are tied together and pulled by the same spring at the same stretch. What is their acceleration?
:::

::: exercise exr:two-forces-angle {level=1 kind=computation}
Two forces act on a body of mass \qty{2.0}{kg} that rests on a smooth level table, as in @fig:exr-two-forces. $\mathbf{F}_1$ is \qty{6.0}{N} along $x$, and $\mathbf{F}_2$ is \qty{8.0}{N} at \qty{60}{\degree} to $x$. Find the size and the direction of the net force, and the acceleration of the body.
:::

::: figure fig:exr-two-forces {fig=m1-03-exr-two-forces width=0.6 alt="Top view of a body on a table with two force arrows: F1 of 6 newtons along x and F2 of 8 newtons at 60 degrees to x."}
The two forces of @exr:two-forces-angle, seen from above.
:::

::: exercise exr:kibble-power {level=2 kind=estimation}
In the moving mode of a Kibble balance the coil moves at 2 mm/s. In the weighing mode it holds a mass of \qty{1}{kg}. (a) Use @eq:kibble to find the product $UI$. (b) The voltage in the moving mode is about 1 V. What current must the coil carry in the weighing mode? (c) To reach 1 part in $10^8$, how well must the balance know the speed?
:::

## The second law

::: exercise exr:stop-car {level=1 kind=context}
A car of \qty{1500}{kg} moves at \qty{25}{m/s} (\qty{90}{km/h}) on a level road. The driver brakes and the car stops in \qty{50}{m}, with a constant deceleration. Find the deceleration, the time to stop and the friction of the road on the car.
:::

::: exercise exr:block-pulled-angle {level=2 kind=computation}
A block of \qty{5.0}{kg} lies on a level floor with no friction. A rope pulls it with \qty{20}{N} at \qty{30}{\degree} above the horizontal, as in @fig:exr-block-angle. (a) Find the acceleration of the block. (b) Find the normal force of the floor. (c) What pull along the same rope lifts the block off the floor?
:::

::: figure fig:exr-block-angle {fig=m1-03-exr-block-angle width=0.7 alt="A block on a level floor pulled by a rope at 30 degrees above the horizontal with a force of 20 newtons."}
The block of @exr:block-pulled-angle and its rope.
:::

::: exercise exr:lift-scale-rope {level=2 kind=context}
A lift car of \qty{440}{kg} carries a person of \qty{60}{kg} who stands on a bathroom scale, as in @fig:exr-lift-rope. The cable pulls up on the car with \qty{5.5}{kN}. (a) Draw the free-body diagram of the car with the person as one body, and find the acceleration. (b) Draw the free-body diagram of the person, and find the reading of the scale in kilograms. (c) At what tension does the scale read \qty{60}{kg}?
:::

::: figure fig:exr-lift-rope {fig=m1-03-exr-lift-rope width=0.6 alt="A lift car hangs from a cable with tension 5.5 kilonewtons. Inside, a person stands on a scale."}
The lift of @exr:lift-scale-rope.
:::

::: exercise exr:jump-force {level=2 kind=estimation}
Stand, bend your knees, and jump straight up. Estimate the mean force of the floor on your feet while you push off. Use your own mass, the depth of the crouch and the height of the jump, and state each number that you assume. Compare the force with your weight.
:::

## The third law

::: exercise exr:book-pairs {level=1 kind=computation}
A book of \qty{1.2}{kg} lies on a table, and a hand presses down on it with \qty{5.0}{N}. (a) Draw the free-body diagram of the book and find the normal force of the table. (b) For each force on the book, name its interaction pair: the body that exerts it, the body on which it acts, its size and its direction.
:::

## Free-body diagrams and systems

::: exercise exr:three-blocks {level=2 kind=computation}
Three blocks of \qty{1.0}{kg}, \qty{2.0}{kg} and \qty{3.0}{kg} lie in a row on a level table with no friction. Two light strings join them, as in @fig:exr-three-blocks. A hand pulls the \qty{3.0}{kg} block with a horizontal force of \qty{12}{N}. (a) Find the acceleration and the tension of each string. (b) Now the hand pulls the \qty{1.0}{kg} block with the same force in the other direction. Find the two tensions again. Draw the free-body diagram of each block.
:::

::: figure fig:exr-three-blocks {fig=m1-03-exr-three-blocks width=0.8 alt="Three blocks of 1, 2 and 3 kilograms in a row on a table, joined by two strings. A force of 12 newtons pulls the 3 kilogram block to the right."}
The three blocks of @exr:three-blocks.
:::

::: exercise exr:atwood-rider {level=2 kind=computation}
An Atwood machine has two masses of \qty{1.0}{kg}. A small rider of \qty{0.10}{kg} sits on top of the mass on the right, as in @fig:exr-atwood-rider. The system starts from rest. (a) Find the acceleration and the tension of the string. (b) Find the force of the mass on the rider. (c) After the right mass falls \qty{0.40}{m}, a ring lifts the rider off. Find the speed of the masses at this instant, and describe their motion after it.
:::

::: figure fig:exr-atwood-rider {fig=m1-03-exr-atwood-rider width=0.5 alt="An Atwood machine with two masses of 1.0 kilogram. A small rider of 0.10 kilogram sits on the right mass. A ring is fixed 0.40 metres below the rider."}
The Atwood machine with a rider of @exr:atwood-rider. The ring lets the right mass pass and stops the rider.
:::

::: exercise exr:atwood-table {level=2 kind=derivation}
A block of mass $m_1$ lies on a level table with no friction. A light string joins it over a light pulley with no friction at the edge of the table to a mass $m_2$ that hangs. (a) Draw the free-body diagram of each mass and write the constraint. (b) Derive the acceleration and the tension. (c) Check your results for $m_1 = 0$, for $m_2 = 0$ and for $m_1 \gg m_2$. (d) Find both for $m_1 = \qty{2.0}{kg}$ and $m_2 = \qty{0.50}{kg}$.
:::

::: exercise exr:chain-table {level=3 kind=computation}
A uniform chain of length \qty{1.0}{m} lies on a level table with no friction, with \qty{0.20}{m} of it over a smooth edge, as in @fig:exr-chain-table. It starts from rest. (a) Show that the length $y$ over the edge obeys $\ddot{y} = (g/L)y$. (b) Solve this equation for the initial values of the problem. (c) Find the time at which the chain leaves the table, and its speed then.
:::

::: figure fig:exr-chain-table {fig=m1-03-exr-chain-table width=0.6 alt="A chain lies on a table with a length y hanging over the edge. The total length is L."}
The chain of @exr:chain-table. The length over the edge is $y$, and the total length is $L$.
:::

::: exercise exr:quadratic-drag {level=3 kind=derivation}
A cyclist and a bicycle of total mass \qty{80}{kg} coast on a level road at \qty{10}{m/s}. Neglect all forces along the road except the drag of the air, $F = -bv^2$ with $b = \qty{0.20}{kg/m}$. (a) Solve the equation of motion for $v(t)$ and $x(t)$. (b) When is the speed half its start value, and how far has the cyclist gone by then? (c) Does the cyclist ever stop? Does the distance have a limit?
:::

## Solving the equation of motion

::: exercise exr:euler-midpoint {level=2 kind=computation}
Use the program `examples/M1/newton1d`, or a spreadsheet, for the rounded sprinter model $F/m = \qty{10}{m/s^2} - v/(\qty{1.0}{s})$ from rest. (a) With $\Delta t = \qty{0.1}{s}$, find the Euler value of $v$ at $t = \qty{1.0}{s}$ and compare it with the exact value. (b) Start at $\Delta t = \qty{0.1}{s}$ and halve the step until the error of $v$ at $t = \qty{2.0}{s}$ is less than \qty{0.01}{m/s}. Do this for both methods. (c) How many times does each method compute the force to reach this error?
:::

::: exercise exr:bolt-splits {level=2 kind=data}
The data set `berlin-2009-100m` gives the time of Bolt at each \qty{10}{m} mark of the \qty{100}{m} final of Berlin 2009, from the gun [@graubner2011]. He passed \qty{10}{m} at \qty{1.88}{s}, \qty{20}{m} at \qty{2.88}{s} and \qty{30}{m} at \qty{3.78}{s}, and his reaction time was \qty{0.146}{s}. Each time has an uncertainty of \qty{0.02}{s}. (a) Find his mean speed from 10 to \qty{20}{m} and from 20 to \qty{30}{m}. (b) Take each mean speed as the speed at the middle time of its interval, from the start of his motion. Find his mean acceleration between the two middle times, and the net force per kilogram. (c) The model of @sec:equations-of-motion gives $F_\text{net}/m = (v_\text{max}/\tau)e^{-t/\tau}$ with $v_\text{max} = \qty{12.21}{m/s}$ and $\tau = \qty{1.24}{s}$. Compare it with (b) at the time halfway between the two middle times. (d) Find the uncertainty of the result of (b). Why is a fit of the model to all ten times a better way to find the force?
:::

::: exercise exr:tow-rope {level=2 kind=context}
Your car of 1.5 t has a flat battery on a road that climbs at \qty{10}{\degree} to the horizontal. A friend wants to tow it up the road with a tow rope that is rated for \qty{5.0}{kN}, as in @fig:exr-tow-rope. The rolling friction of the car is about 1.5 percent of its weight. You want to reach a walking speed of \qty{1.4}{m/s} in about \qty{3}{s}. Is the rope strong enough? What should the driver of the tow car avoid?
:::

::: figure fig:exr-tow-rope {fig=m1-03-exr-tow-rope width=0.8 alt="Two cars on a road that climbs at 10 degrees. A tow rope joins the front car to the car behind it."}
The tow of @exr:tow-rope.
:::

## The labs

::: exercise exr:cart-lab-predict {level=1 kind=data}
In @lab:cart-second-law the fit of @fig:cart-a-vs-force gave $M = \qty{1.207}{kg} \pm \qty{0.021}{kg}$ and $F_f = \qty{0.09}{N} \pm \qty{0.03}{N}$. (a) Predict the acceleration of the cart with \qty{0.400}{kg} in the bag and the same total mass. (b) Which of the two uncertainties adds more to the uncertainty of the prediction? (c) Find the tension in the string while the bag falls. Is it equal to the weight of the bag?
:::
