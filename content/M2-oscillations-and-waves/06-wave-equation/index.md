---
title: The wave equation
---

::: figure fig:weq-opening {fig=m2-06-opening width=0.75}
A pulse on a long soft spring that lies stretched on a smooth floor, seen from above in eight frames, \qty{0.05}{s} apart. Follow the bump from frame to frame, and then follow the marked coil. The frames are computed from the model of this chapter; they are not a video.
:::

Stretch a long soft spring across a smooth floor, and give one end a quick flick to the side. A bump runs along the spring to the far end. @fig:weq-opening shows it in eight frames. Look at two things. The bump moves the same distance from one frame to the next, so it has a steady speed. It also keeps its shape. Now look at the marked coil. It moves to the side and comes back, but it does not go along with the bump. What moves along the spring is a shape, not the coils.

Chapter 5 found the modes of a chain of beads joined by springs. A real spring, a rope or a guitar string is not a few beads but a great many. They are so close together that we cannot see them. This chapter asks what happens to the equations of the chain when the number of beads becomes infinite. The answer is one equation for the displacement $y(x, t)$ of every point of the string at every time: the wave equation. This equation contains the speed of the bump, and two numbers set that speed: the tension and the mass per length.

The wave equation is the first equation in this book with two independent variables, the place $x$ and the time $t$. Its solutions are shapes that move at one speed to the left and to the right. d'Alembert found them in 1747. From them we get the motion of a plucked string, the harmonic waves that the rest of the volume uses, and the rule that two waves pass through each other without a change. The chapter ends where the equation stops being true, with a hard pluck and the crack of a whip. In the lab you measure the speed of a pulse on a rope for five tensions.

## Goals

After this chapter you can:

- take the continuum limit of a chain of beads, and derive the wave equation of a string from Newton's second law for a small piece;
- find the wave speed $v = \sqrt{F_\mathrm{T}/\mu}$ of a string, and the speed of a longitudinal wave on a spring and in a rod;
- solve the wave equation by d'Alembert's method, and draw the motion of a string from its shape and its velocity at one time;
- describe a harmonic wave by its amplitude, its wave number and its angular frequency, and use $\omega = vk$;
- add two waves, and say when the linear wave equation fails;
- measure the speed of a pulse on a rope for several tensions, and find the mass per length from the fit.

## Are you ready?

This chapter uses the second difference of M1 Chapter 1, the tension of M1 Chapter 4, the chain of beads of Chapter 5, and partial derivatives. Try the questions. If an answer is wrong, read again the place named after the question.

::: check chk:weq-ready
1. Find $\partial f/\partial x$, $\partial f/\partial t$, $\partial^2 f/\partial x^2$ and $\partial^2 f/\partial t^2$ for $f(x, t) = \sin(x - 3t)$. (math3:N2)
2. Three beads sit at the heights $y_1 = \qty{2.0}{mm}$, $y_2 = \qty{5.0}{mm}$ and $y_3 = \qty{6.0}{mm}$. Find the second difference $y_3 - 2y_2 + y_1$. Is the middle bead above or below the straight line through the outer two? (M1 Chapter 1, @eq:second-difference)
3. A rope hangs from a hook and holds a bag of \qty{2.0}{kg} at rest. The mass of the rope is small. Find the tension in the rope. (M1 Chapter 4, @mod:ideal-rope)
4. Write the Taylor series of $y(x + a)$ in powers of $a$, up to the term in $a^3$. (math3:N1)
5. Find $\sin 0.10$ and compare it with $0.10$ and with $\tan 0.10$. (math3:N1)
:::

## Predict

::: figure fig:weq-predict {fig=m2-06-predict width=1}
(a) A tall pulse and a low pulse of the same width on one rope, both sent toward the wall at the same time. (b) The end of the same rope moved up and down once, slowly and then quickly.
:::

Before you read on, write down your answers to the two questions of @fig:weq-predict. In (a), which pulse reaches the wall first, the tall one or the low one, or do they arrive together? In (b), the slow shake makes a wide pulse and the quick shake makes a narrow pulse. Which one is faster? Then say what you think the speed of a pulse depends on. @sec:weq-string answers the first question, and @sec:weq-dalembert answers the second.
