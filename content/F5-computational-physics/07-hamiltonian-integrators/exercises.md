---
title: Exercises
---

## Phase space

::: exercise exr:ham-predict-check {level=1 kind=context}
Return to your predictions at the start of the chapter. (a) By what factor does Euler's method change the energy of the oscillator in one period of 64 steps? Which property of its step causes it? (b) What part of the energy does RK4 keep after a million periods with 64 steps a period? Why does the loss not stop? (c) Within which band does the energy of the leapfrog stay? (d) What happens to the area of a disk of states that the true motion of a pendulum carries?
:::

::: exercise exr:ham-hamilton-check {level=1 kind=derivation}
A ball of mass $m$ moves up and down in the uniform field $g$, with the height $z$ and the momentum $p$. Its energy is $H = p^2/(2m) + mgz$. (a) Write Hamilton's equations, and check that they give Newton's second law. (b) Solve them from $z(0) = z_0$, $p(0) = p_0$. (c) What shape do the curves of constant $H$ have in the phase plane? (d) Write the map from $(z_0, p_0)$ to $(z(t), p(t))$ as a matrix acting on $(z_0, p_0)$, plus a shift. Show that it keeps areas.
:::

::: exercise exr:ham-friction {level=2 kind=derivation}
The damped oscillator obeys $\ddot q = -q - \gamma\dot q$, with $\gamma > 0$. (a) Write it as a system for $(q, p)$ with $p = \dot q$. (b) Find the divergence of the velocity $(\dot q, \dot p)$ in the phase plane. (c) Use the steps of @sec:ham-phase-space to show that every area shrinks as $e^{-\gamma t}$. (d) With $\gamma = 0.1$, how long does it take an area to halve? (e) Can this system have a Hamiltonian of the form @eq:ham-equations?
:::

::: exercise exr:ham-euler-area {level=2 kind=computation}
Euler's method multiplies the energy of the oscillator by $1 + h^2$ at each step. (a) Show that $n$ steps a period multiply it by $(1 + 4\pi^2/n^2)^n$ in one period. (b) Find the least $n$ for which the gain in one period is below 1 percent. (c) The leapfrog keeps the energy within 0.25 percent for ever with 64 steps a period. How many times as many steps does Euler's method need for a gain of 1 percent in a single period?
:::

## The leapfrog

::: exercise exr:ham-symplectic-matrix {level=2 kind=derivation}
Symplectic Euler has the matrix $\begin{pmatrix} 1 - h^2 & h \\ -h & 1 \end{pmatrix}$ on the oscillator. (a) Show that it keeps $K = q^2 + p^2 - hqp$ exactly. (b) What curve is $K = 1$ for a small $h$? (c) Use the trace and the determinant to show that it is stable for $h < 2$. (d) Take three steps with $h = 0.5$ from $(1, 0)$, and check $K$ after each.
:::

::: exercise exr:ham-verlet-stormer {level=1 kind=derivation}
(a) Derive @eq:ham-velocity-verlet from @eq:ham-leapfrog. (b) Take one step of @eq:ham-velocity-verlet from $(q_n, p_n)$ with the step $-h$. Show that it lands at $q_{n-1} = q_n - h\,p_n + \tfrac{h^2}{2}a(q_n)$. (c) Show that $p_n = (q_{n+1} - q_{n-1})/(2h)$ exactly. (d) @eq:ham-stormer needs $q_0$ and $q_1$ to start. Which form gives $q_1$ from $q_0$ and $p_0$?
:::

::: exercise exr:ham-leapfrog-order {level=2 kind=computation}
(a) Expand $q(t \pm h)$ in Taylor's series, and show that $q(t + h) - 2q(t) + q(t - h) = h^2\ddot q + \tfrac{1}{12}h^4q^{(4)} + O(h^6)$. (b) Take one leapfrog step of the oscillator from $(1, 0)$. Compare $q_1$ and $p_1$ with $\cos h$ and $-\sin h$, to the first term that differs. (c) The leapfrog with $h = 0.5$ runs 1.07 percent fast. After how many periods is it half a period ahead of the true oscillator? (d) How does the error of the phase at a fixed time depend on $h$?
:::

::: exercise exr:ham-hexagon {level=2 kind=computation}
Take the leapfrog on the oscillator with the long step $h = 1$. (a) Write the matrix @eq:ham-leapfrog-matrix. (b) Take six steps from $(1, 0)$, by hand. Where does the sixth step land? (c) Show that all six points lie on the ellipse $\tfrac34 q^2 + p^2 = \tfrac34$, and relate it to @eq:ham-shadow-osc. (d) The true period is $2\pi$. By what percent does the leapfrog run fast?
:::

## Energy over long runs

::: exercise exr:ham-drift-cost {level=3 kind=computation}
RK4 follows the oscillator for a million periods with $n$ steps a period. (a) Use $|R(ih)|^2 \approx 1 - h^6/72$ to show that the energy falls by about $10^6 (2\pi)^6/(72\,n^5)$. (b) Find the least $n$ for which this fall stays below 0.24096 percent, the band of the leapfrog with 64 steps. (c) How many forces does RK4 then need a period, and how many times the 64 of the leapfrog is that?
:::

::: exercise exr:ham-shadow-check {level=3 kind=derivation}
(a) Apply @eq:ham-shadow to the oscillator, $V = q^2/2$. (b) Show that the result equals $(1 + h^2/6)$ times the $\tilde H$ of @eq:ham-shadow-osc, up to terms of the order $h^4$. (c) Why does the leapfrog keep any function of $\tilde H$ when it keeps $\tilde H$? What does that say about how unique a shadow is? (d) The pendulum starts from 90 degrees at rest. With $h = 0.1$, find $\tilde H_0 - H_0$ from @eq:ham-shadow.
:::

::: exercise exr:ham-energy-size {level=2 kind=computation}
In a simulation of water, the bond between oxygen and hydrogen vibrates at the wavenumber $3700\ \mathrm{cm^{-1}}$. Its period is $1/(c\tilde\nu)$, with $c = 2.99792458 \times 10^{10}\ \mathrm{cm/s}$. A common step is 1 fs. (a) Find the period and $\omega h$. (b) Find the width $\omega^2h^2/4$ of the band of the energy of the bond under the leapfrog. (c) Find the longest stable step. (d) Which step makes the band 1 percent wide?
:::
