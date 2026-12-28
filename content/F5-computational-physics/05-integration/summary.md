---
title: Summary
---

- An inertial navigator integrates measured accelerations twice. An offset $b$ in the readings gives the position error $b t^2/2$. The offset of the phone, 0.0163 m/s², would drift 106 km in an hour.
- The trapezoid rule @eq:qdr-trapezoid joins the values by chords, and Simpson's rule @eq:qdr-simpson puts a parabola through each pair of panels. Simpson's rule needs an even number of panels.
- A Taylor expansion about the middle of a panel gives the trapezoid error $h^3 f''/12$ per panel. If $f''$ is continuous on $[a, b]$, the composite error is $(b - a)h^2 f''(\xi)/12$, @eq:qdr-trapezoid-error, of order 2.
- If $f''''$ is continuous, the Simpson error is $(b - a)h^4 f''''(\xi)/180$, @eq:qdr-simpson-error, of order 4. Without those derivatives the orders drop. For $\sqrt{x}$ on $[0, 1]$ both errors fall as $h^{3/2}$.
- For $\int_0^\pi \sin x\,\mathrm{d}x$ with 4 panels, the errors are $-0.1039$ and $+0.00456$. Each doubling of the panels divides them by 4.00 and 16.0.
- Two steps estimate the error with no exact value: $T(h/2) - I \approx (T(h) - T(h/2))/3$, @eq:qdr-two-step. For Simpson's rule the divisor is 15. For the sine the estimate agrees with the true error to about 1 percent with 4 and 8 panels.
- If $f$ has enough continuous derivatives, the trapezoid error is a series in even powers of $h$, the Euler-Maclaurin formula @eq:qdr-euler-maclaurin. Its constants depend only on the odd derivatives at the two ends.
- One step of Richardson extrapolation of the trapezoid rule, @eq:qdr-richardson, is Simpson's rule. Romberg's table @eq:qdr-romberg removes one more even power per column. For the sine, 33 values give an error near $10^{-12}$, against $1.0 \times 10^{-6}$ for Simpson's rule.
- For a smooth integrand that is periodic over the interval, every constant of the Euler-Maclaurin formula vanishes. The trapezoid rule then converges faster than any power of $h$. For the dipole integral $Z = 2\pi I_0(1)$ it reaches $1.3 \times 10^{-6}$ with 8 panels, while Simpson's rule is worse in every row.
- A rule with $n$ free nodes and weights, @eq:qdr-gauss-form, can be exact for every polynomial of degree up to $2n - 1$. The two-point rule uses $\pm 1/\sqrt3$ with the weights 1.
- The Gauss-Legendre nodes are the roots of $P_n$, from the recurrence @eq:qdr-legendre and Newton's method. Its weights @eq:qdr-gauss-weights are positive. If $f$ has a continuous derivative of order $2n$, the error is @eq:qdr-gauss-error.
- For the sine, 8 Gauss points reach $4 \times 10^{-15}$. A Gauss rule needs values at its own nodes, so it does not suit samples at equal steps.
- The period of a pendulum, @eq:qdr-pendulum, has an integrand that is infinite at the turning point. The midpoint error falls only as $n^{-1/2}$, and the Gauss error as $1/n$.
- The substitution $\sin(\theta/2) = k\sin\varphi$ gives the smooth integrand of @eq:qdr-pendulum-smooth. At 170° the period is 2.4394 times the small-swing period. With 32 points the Gauss error is $4 \times 10^{-11}$, and the trapezoid rule beats Simpson's from 16 panels on.
- An infinite interval, as in the Planck integral @eq:qdr-planck, can be cut where the tail is known to be small. It can also be mapped onto $[0, 1]$ by $x = u/(1 - u)$. Here the cut at 30 reaches $4 \times 10^{-9}$, and the map needs 32 points for $3 \times 10^{-6}$.
- Running integrals @eq:qdr-running give the velocity and position from readings at a fixed step. The rule's own error is small next to the errors of the readings.
- An offset $b$ adds exactly $b t$ to the velocity and $b t^2/2$ to the position, @eq:qdr-offset-drift. An offset measured from $N_\mathrm{r}$ readings at rest leaves the uncertainty $\sigma/\sqrt{N_\mathrm{r}}$, which still drifts.
- Independent noise $\sigma$ gives $\sigma_v = \sigma\sqrt{\Delta t\,t}$, @eq:qdr-noise-v, and $\sigma_x = \sigma\sqrt{\Delta t\,t^3/3}$, @eq:qdr-noise-x. In an hour at rest the noise of the phone gives about 390 m, against 106 km from its offset.
- The residual offset drifts more than the noise when the motion lasts more than $\tfrac43$ times as long as the rest that measured it, @eq:qdr-drift-ratio. An integral averages random errors, so the offset is what spoils it.
- In the lab, simulated readings of a pushed phone give the offset $0.01626$ m/s² with $u = 0.00174$ m/s². Integrated over the whole record with the offset left in, the position reaches 0.486 m.
- Integrated from rest to rest, between 0.95 s and 1.70 s, the readings give $x = 0.3627 \pm 0.0013$ m. The ruler gives $0.363 \pm 0.002$ m. The velocity at the end is 0.0022 m/s, within its uncertainty of 0.0030 m/s.
- The chapter's evidence refutes three misconceptions. Simpson's rule is not always better than the trapezoid rule, and more points do not always help. The integral of noisy data is smoother than the data.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $h$ | the width of a panel | @sec:qdr-trapezoid |
| $n$ | the number of panels, or of the points of a Gauss rule | @sec:qdr-trapezoid |
| $T(h)$ | the trapezoid rule with the step $h$ | @sec:qdr-trapezoid |
| $S(h)$ | Simpson's rule with the step $h$ | @sec:qdr-trapezoid |
| $I$ | the exact integral | @sec:qdr-trapezoid |
| $\xi$ | a point of the interval in an error formula | @sec:qdr-trapezoid |
| $c_j$ | the constant of the term in $h^{2j}$ of the trapezoid error | @sec:qdr-romberg |
| $T_{i,j}$ | the entry in row $i$ and column $j$ of Romberg's table | @sec:qdr-romberg |
| $Z$ | the integral of the Boltzmann factor of a dipole over a turn | @sec:qdr-romberg |
| $t_k$, $w_k$ | the nodes and weights of a rule on $[-1, 1]$ | @sec:qdr-gauss |
| $P_n$ | the Legendre polynomial of degree $n$ | @sec:qdr-gauss |
| $G_n$ | the Gauss-Legendre rule with $n$ points | @sec:qdr-gauss |
| $\theta_0$ | the amplitude of a pendulum | @sec:qdr-singular |
| $P$, $P_0$ | the period of a pendulum, and its small-swing period | @sec:qdr-singular |
| $k$ | the modulus $\sin(\theta_0/2)$ | @sec:qdr-singular |
| $\varphi$ | the new variable with $\sin(\theta/2) = k\sin\varphi$ | @sec:qdr-singular |
| $\Delta t$ | the time between readings | @sec:qdr-twice |
| $b$, $\hat b$ | the offset of an accelerometer, and its estimate | @sec:qdr-twice |
| $e_i$ | the random error of reading $i$ | @sec:qdr-twice |
| $\sigma$ | the standard deviation of the random error | @sec:qdr-twice |
| $\sigma_v$, $\sigma_x$ | the standard deviations of the velocity and position errors | @sec:qdr-twice |
| $N_\mathrm{r}$, $T_\mathrm{r}$ | the number of readings at rest, and their time | @sec:qdr-twice |
