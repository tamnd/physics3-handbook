---
title: Misconceptions
---

Six wrong ideas about dimensional analysis are common.

::: misconception mis:dan-whole-formula (Dimensional analysis gives the whole formula)
The method gives the powers of the quantities and leaves a dimensionless constant $C$ free (@sec:dan-rayleigh). For the pendulum $C = 2\pi$, for the speed of sound in air $C = \sqrt{1.40}$ and for gravity waves on water $C = 1/\sqrt{2\pi}$ (@sec:dan-limits). A measurement or a full theory must give $C$.
:::

::: misconception mis:dan-constant-one (The constant is always about 1)
The constants of this chapter go from 0.399 to 6.28, so they differ by a factor of about 16 (@sec:dan-limits). A constant near 1 is common, and it makes a dimensional estimate a fair first guess. A factor of 6 is still a large error in a design.
:::

::: misconception mis:dan-any-list (Any list of quantities gives a law)
The law comes from the list, and a wrong list gives a wrong law or none. If the list of the pendulum leaves out $g$, no product of $L$ and $m$ is a time, and the equations ask for $0 = 1$ (@sec:dan-limits). If the list of a water wave has $\gamma_\mathrm{s}$ in place of $g$, the result is the law of ripples, not of ocean waves (@sec:dan-waves).
:::

::: misconception mis:dan-mass-no-part (The mass drops out, so it plays no part)
The mass of the bob drops out of the period because the force of gravity and the inertia both grow with $m$ (@sec:dan-pendulum). The mass is there in the physics, and the two effects cancel. In the same way the density of water drops out of the speed of gravity waves (@sec:dan-waves).
:::

::: misconception mis:dan-no-angle (Dimensional analysis cannot handle an angle)
An angle is dimensionless, so the method cannot find its power. It puts the angle into a free function, $T = \sqrt{L/g}\,f(\theta_0)$ (@sec:dan-pendulum). The function is a part of the answer, and a measurement or a theory finds it, as @fig:dan-amplitude shows for the pendulum.
:::

::: misconception mis:dan-heavy-faster (A heavier bob swings faster)
The heavier bob has a larger weight, and it also has a larger inertia. Dimensional analysis says that $m$ cannot enter the period, because no other quantity of the list has a mass (@sec:dan-pendulum). Swing one nut and then two nuts on a thread of one length, and compare the times of 10 swings. Air drag slows a light bob of large size more, so use small, dense bobs for the test.
:::
