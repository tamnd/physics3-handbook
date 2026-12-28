---
title: Summary
---

- Laskar followed the planets for 200 million years and found their motion chaotic. Laskar and Gastineau followed 2501 Solar Systems for 5 billion years, with a step built for long runs. Such runs need a method whose energy does not drift.
- On the Earth with 32 steps a year, RK4 shrinks the orbit to $a = 0.933$ au in 1000 years, and throws the Earth out in 2169. The leapfrog, with a quarter of the forces, keeps $a$ within 0.1 percent of 1 au for 100,000 years.
- Hamilton's equations @eq:ham-equations write the motion through the energy $H(q, p)$, @eq:ham-energy. If $H$ does not depend on $t$, the chain rule shows that it is constant on the motion.
- The state is a point in the phase plane, and it moves on a level curve of $H$. For the pendulum $H = p^2/2 - \cos q$, the curve $H = 1$ separates swings from turns over the top.
- Liouville's theorem: if $H$ has continuous second derivatives, the motion keeps the area of every patch in the phase plane. The matrix of a short time has the determinant $1 + O(\delta t^2)$, since the mixed derivatives of $H$ are equal. A disk of the pendulum is drawn out into an arc and keeps its area 0.38485.
- A map that keeps areas with their orientation is symplectic, and a method whose step is such a map is a symplectic integrator. Friction breaks the rule: areas shrink as $e^{-\gamma t}$.
- Euler's step @eq:ham-euler has the determinant $1 - h^2a'(q)$. On the oscillator it stretches every area, and the energy, by $1 + h^2$ a step, 1.85 times in a period of 64 steps. On the pendulum it grows areas where $|q| < \pi/2$ and shrinks them nearer the top.
- A kick changes $p$ by $h\,a(q)$ and a drift changes $q$ by $h\,p$. Each is the exact motion of half of $H$, a shear with the determinant 1. Any chain of kicks and drifts is symplectic.
- Symplectic Euler @eq:ham-symplectic-euler is a kick and a drift, of order 1. The leapfrog @eq:ham-leapfrog is a half kick, a drift and a half kick. It has the equal forms velocity Verlet @eq:ham-velocity-verlet and Størmer's @eq:ham-stormer.
- The leapfrog has order 2, takes one force a step, is symplectic, and runs backwards with the step $-h$.
- On the oscillator the leapfrog has the matrix @eq:ham-leapfrog-matrix, with the determinant 1 and the trace $2 - h^2$. With $h = 0.5$, Euler's method has the determinant 1.25 and the two symplectic methods 1. The leapfrog is stable for $h < 2/\omega$. Inside that range each step turns the state by $\theta$ with $\cos\theta = 1 - h^2/2$. So the computed motion runs fast, by a fraction of about $h^2/24$ for a short step.
- An energy drift is a steady change of the energy that grows with the run. RK4 multiplies the energy of the oscillator by $1 - h^6/72 + h^8/576$ at every step. With 64 steps a period it keeps 45 percent of the energy after a million periods. At the cost of the leapfrog it keeps $10^{-347}$.
- The leapfrog keeps the shadow Hamiltonian @eq:ham-shadow-osc of the oscillator exactly. Its energy stays in the band @eq:ham-band of relative width $\omega^2h^2/4$, between 0.997590 and 1 for 64 steps a period, for a million periods. To match it, RK4 needs 205 steps a period, 12.8 times the forces.
- For an analytic $H$, a fixed small step and a bounded orbit, a symplectic method of order $r$ has a shadow $H + O(h^r)$. It keeps the shadow over times exponentially long in $1/h$. The shadow of the leapfrog starts as @eq:ham-shadow.
- On the pendulum from 90 degrees, each halving of the step divides the error of $H$ by 4.00. It divides that of the corrected energy by 16. The error of RK4 is smaller at $t = 1000$ but grows in proportion to time, and passes the largest error of the leapfrog by $t = 4000$.
- The leapfrog keeps the energy, not the phase: with 64 steps a period it is 402 periods ahead after a million. A step that changes from step to step, or a force with a kink, breaks the shadow.
- The Laplace-Runge-Lenz vector @eq:ham-lrl points from the Sun to the perihelion and has the length $GMe$. Under a force of exactly $1/r^2$ it is constant. Its angle, read once an orbit, gives the direction of the perihelion.
- The leapfrog follows a shadow whose force is not exactly $1/r^2$, so its orbits turn backward. With 32 steps a year the perihelion of the Earth turns 3.35 degrees an orbit, while the size of the orbit stays within 0.1 percent. The turn falls as $h^2$.
- For Mercury the turn is $71.32/n^2$ rad an orbit with $n$ steps an orbit. Below 1 arcsecond a century needs $n \ge 78\,200$. With 11 900 steps the computed turn equals the 43 arcseconds of relativity, while the energy stays within $7.6 \times 10^{-8}$.
- A step taken as $\eta r^{3/2}$ from the state at its start makes the leapfrog neither reversible nor symplectic. Take an orbit with $e = 0.9$ and 1000 steps an orbit. After one orbit, its error is more than 12 000 times smaller than that of the fixed step. But it grows in proportion to the number of orbits, and passes the fixed step after about 14 000 orbits. A step chosen from both ends makes the method reversible again, which stops the drift on such orbits. A change of time keeps a shadow Hamiltonian.
- A step with $-h$ undoes a leapfrog step stage by stage, so the leapfrog is time-reversible. A step of Euler's method forward and back multiplies the distance from the origin by $1 + h^2$. On the oscillator a pair of RK4 steps multiplies the amplitude by $1 - h^6/72 + h^8/576$.
- Run forward and back, the leapfrog returns the pendulum to its start to within $6.2 \times 10^{-12}$, the level of rounding. RK4 misses by an amount that goes as $Th^5$ at first and grows faster later, as its energy drifts and its phase falls behind. Levesque and Verlet made the leapfrog exactly reversible with integer arithmetic.
- The lab swings a phone from 90 degrees and times each period from the gyroscope; the readings shown are simulated. The period falls from 2.048 to 1.976 s as the amplitude falls from 89.55 to 79.85 degrees. These periods are 18 and 14 percent longer than the small-swing period 1.7373 s. The leapfrog at each measured amplitude agrees within the noise: the differences have the mean 0.04 ms and the spread 0.82 ms over 29 periods. Neighbouring periods share a turning point, so the mean has the standard error 0.04 ms, not $0.82/\sqrt{29}$.
- A higher order does not mean a better long run. Keeping the energy does not mean the code is right. The leapfrog does not keep $H$ exactly, only its shadow. A step that changes along the run can destroy the shadow.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $q$ | the position, or the angle of the pendulum | @sec:ham-phase-space |
| $p$ | the momentum, equal to the velocity for a unit mass | @sec:ham-phase-space |
| $H$ | the Hamiltonian, the energy as a function of $q$ and $p$ | @sec:ham-phase-space |
| $V(q)$ | the potential energy | @sec:ham-phase-space |
| $a(q)$ | the acceleration, $-V'(q)$ | @sec:ham-phase-space |
| $J$ | the matrix of the derivatives of a map of the phase plane | @sec:ham-phase-space |
| $\gamma$ | the damping rate of the oscillator with friction | @sec:ham-phase-space |
| $h$ | the step in time | @sec:ham-phase-space |
| $q_n$ | the computed position after $n$ steps | @sec:ham-phase-space |
| $p_n$ | the computed momentum after $n$ steps | @sec:ham-phase-space |
| $p_{n+1/2}$ | the momentum after the first half kick of a leapfrog step | @sec:ham-leapfrog |
| $M$ | the matrix of one leapfrog step on the oscillator | @sec:ham-leapfrog |
| $\theta$ | the angle by which one leapfrog step turns the state of the oscillator | @sec:ham-leapfrog |
| $\omega$ | the angular frequency of the oscillator | @sec:ham-leapfrog |
| $\tilde H$ | the shadow Hamiltonian | @sec:ham-energy |
| $A$ | $1 - h^2/2$, the diagonal of $M$ | @sec:ham-energy |
| $c$ | $1 - h^2/4$, the factor of $q^2$ in the shadow of the oscillator | @sec:ham-energy |
| $r$ | the order of a symplectic method | @sec:ham-energy |
| $\mathbf{q}$ | the position of a planet | @sec:ham-orbits |
| $\mathbf{p}$ | the momentum of a planet per unit mass | @sec:ham-orbits |
| $\ell$ | the angular momentum of a planet per unit mass | @sec:ham-orbits |
| $\mathbf{A}$ | the Laplace-Runge-Lenz vector, pointing to the perihelion | @sec:ham-orbits |
| $e$ | the eccentricity of an orbit | @sec:ham-orbits |
| $C$ | the constant in the turn $C/n^2$ of the perihelion per orbit | @sec:ham-orbits |
| $\eta$ | the factor in the step $\eta r^{3/2}$ that changes along an orbit | @sec:ham-orbits |
| $L$ | the length of the pendulum, from the line of the hooks to the centre of the phone | @sec:ham-pendulum-lab |
| $g$ | the acceleration of gravity | @sec:ham-pendulum-lab |
| $\omega_0$ | $\sqrt{g/L}$, the angular frequency of small swings | @sec:ham-pendulum-lab |
