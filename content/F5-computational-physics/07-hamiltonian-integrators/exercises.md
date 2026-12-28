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

## Orbits

::: exercise exr:ham-lrl {level=3 kind=derivation}
A planet moves in the plane under $\dot{\mathbf{q}} = \mathbf{p}$ and $\dot{\mathbf{p}} = -GM\,\mathbf{q}/r^3$. Let $\ell = q_xp_y - q_yp_x$, and let $\mathbf{A}$ be the vector of @eq:ham-lrl. (a) Show that $\ell$ is constant. (b) Show that $dA_x/dt = 0$. The same steps give $dA_y/dt = 0$. (c) At perihelion, $\mathbf{q} = (a(1 - e), 0)$ and $\mathbf{p} = (0, v)$ with $v^2 = GM(1 + e)/(a(1 - e))$. Show that $\mathbf{A} = (GMe, 0)$. (d) Show that $\mathbf{A} \cdot \mathbf{q} = \ell^2 - GMr$. Let $\phi$ be the angle between $\mathbf{A}$ and $\mathbf{q}$. Derive the orbit $r = (\ell^2/GM)/(1 + e\cos\phi)$.
:::

::: exercise exr:ham-earth-step {level=1 kind=computation}
The test `ExamplePerihelion` turns the perihelion of the Earth by $-3.7432 \times 10^{-3}$ rad an orbit with 128 steps a year. (a) Write the turn as $C/n^2$, and find $C$. (b) Predict the turn with 1000 steps a year. (c) How many steps a year keep the computed turn below 1 arcsecond a century? (d) Compare $C$ with the 71.32 of Mercury in @ex:ham-mercury-step. Does $C$ depend on the size of the orbit, or on its shape?
:::

::: exercise exr:ham-adaptive-cost {level=2 kind=computation}
Use @tbl:ham-adaptive. (a) With 4000 steps an orbit, how fast does the error of the step from $r$ grow per orbit? After about how many orbits does the fixed step catch up? Compare with the 14 000 orbits found for 1000 steps. (b) By what factor does the error of the fixed step fall from 1000 to 4000 steps an orbit? What order does that show? (c) By what factor does the growth per orbit of the step from $r$ fall? (d) A run must follow the comet for a million orbits. Which step would you choose, and why?
:::

## Time reversal

::: exercise exr:ham-reverse-euler {level=2 kind=derivation}
On the oscillator, Euler's step has the matrix $E(h) = \begin{pmatrix} 1 & h \\ -h & 1 \end{pmatrix}$. (a) Compute $E(-h)E(h)$, and explain the factor $1 + h^2$ of @sec:ham-reversal. (b) Symplectic Euler @eq:ham-symplectic-euler kicks and then drifts. Show that a step with $h$ and then a step with $-h$ do not return the oscillator to its start. (c) Now kick and drift with $h$, then drift and kick with $-h$. Show that this returns any system to its start. (d) Show that a drift and kick with $h/2$, after a kick and drift with $h/2$, make one leapfrog step.
:::

::: exercise exr:ham-rk4-return {level=2 kind=context}
RK4 runs the oscillator from $(1, 0)$ with $h = 0.2$ to the time $T$ and back. (a) Use the factor $|R(ih)|^2$ to find the distance of the end from the start for $T = 10$ and $T = 1000$. (b) The pendulum from 90 degrees misses by $8.7 \times 10^{-5}$ and 0.59 in `Example_reversal`. Which of the two runs agrees with the oscillator, and which does not? (c) On the oscillator, the end lies on the line from the origin through the start. Why? Why does the end of the pendulum not lie on that line?
:::

## The lab

::: exercise exr:ham-lab-series {level=2 kind=computation}
For a pendulum let go from the angle $\theta_0$, the period has the series $T = T_0\bigl(1 + \theta_0^2/16 + 11\theta_0^4/3072 + \dots\bigr)$, with $T_0 = 2\pi\sqrt{L/g}$. (a) Take $L = 0.75$ m, $g = 9.81$ m/s² and $\theta_0 = 89.55$ degrees. Find $T$ from the first two terms, and from the first three. Compare both with the leapfrog period 2.0470 s of @tbl:ham-swing. (b) Use the first two terms to find the amplitude at which the small-swing formula is 1 percent short. (c) Why does the lab use the leapfrog and not the series?
:::

::: exercise exr:ham-lab-size {level=2 kind=context}
In a real run the phone is not a point. Take it as a thin rod 15 cm long, with its centre 0.75 m below the line of the hooks. Its moment of inertia about its centre is $mb^2/12$, with $b$ its length. (a) The pendulum behaves as a point at the length $L + I/(mL)$. Find the extra length. (b) By what fraction, and by how many milliseconds, does this lengthen a period of 2.047 s? (c) Compare that with the standard error of 0.04 ms of the mean difference in @sec:ham-pendulum-lab. Would it show in your run? (d) How would you change the analysis to allow for it?
:::
