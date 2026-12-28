---
title: Summary
---

- A path is any choice of the coordinates as functions of time between two times. Its action is $S = \int\mathcal{L}\,\mathrm{d}t$, one number for the whole path, in joule seconds.
- For a ball thrown \qty{4.0}{m} in \qty{1.0}{s}, the paths $z_a = a\,\tfrac12 g\,t(T - t)$ have $S(a) = \tfrac12 mv_x^2T + (mg^2T^3/24)(a^2 - 2a)$. The true path $a = 1$ has the lowest action, \qty{0.599}{J.s} for a ball of \qty{0.15}{kg}; the straight line has \qty{1.20}{J.s}.
- The action is the area under $\mathcal{L}$ against time. A higher arc gains potential energy and lowers $S$, but needs more speed and raises it; the true path balances the two.
- A bend $\eta$ with fixed ends changes the action of the true throw only at the second order. The change is $\pi^2m\varepsilon^2/(4T)$, or \qty{0.0037}{J.s} for a sine bend of \qty{0.10}{m}. A path with no first-order change is a path of stationary action.
- The first variation of any action is $\delta S = \varepsilon\int(\partial\mathcal{L}/\partial q - \frac{\mathrm{d}}{\mathrm{d}t}\partial\mathcal{L}/\partial\dot q)\,\eta\,\mathrm{d}t$. Since it must vanish for every bend, the bracket is zero, and Lagrange's equations follow.
- Hamilton's principle: of all paths between given places at two given times, the motion follows the one whose action is stationary. It holds in any coordinates, since the action does not depend on how the positions are named.
- A wrong path has a slope in the space of paths. For the low arc $a = 0.5$, a bend of \qty{1.0}{cm} upward lowers the action by \qty{0.0047}{J.s}.
- Newton's laws need a start; Hamilton's principle needs two ends. Both give two numbers for each coordinate.
- The second-order change is $\tfrac12\int(m\dot\eta^2 - U''\eta^2)\,\mathrm{d}t$. With $U'' \le 0$, as for a free particle or uniform gravity, every true path is a minimum.
- For an oscillator the bend $\sin(n\pi t/T)$ changes the action by $\tfrac14 m\varepsilon^2T(n^2\pi^2/T^2 - \omega_0^2)$. Past half a period the bend $n = 1$ lowers it, and the true path is a saddle, though still stationary.
- True paths from one start that meet again mark a kinetic focus. A true path is a minimum if it ends before the first focus, and a saddle after it. The oscillator has its focus after half a period; a ball in uniform gravity has none.
- Fermat's principle for light has the same form, with the time in place of the action. Light obeys it because it is a wave whose paths add in step only near the stationary one.
- In quantum mechanics each path carries an arrow that turns once for each $h$ of action. The paths that add up lie within $\varepsilon_\hbar = \sqrt{4\hbar T/(\pi^2m)}$ of the classical one: \qty{1.7e-17}{m} for the ball, \qty{2.2e-7}{m} for an electron over \qty{1.0}{ns}.
- A constraint $f = 0$ enters the action as $\int(\mathcal{L} + \lambda f)\,\mathrm{d}t$. A bend of $\lambda$ gives back the constraint, and a bend of $q_j$ gives Lagrange's equations with the multiplier.
- At rest the action is $-U(t_2 - t_1)$, so statics asks for a stationary $U$. A chain of \qty{1.0}{m} between nails \qty{0.80}{m} apart hangs as the catenary $Y = b\cosh(x/b)$, with $b = \qty{0.338}{m}$ and a sag of \qty{0.265}{m}.
- Lagrangians that differ by $\mathrm{d}F/\mathrm{d}t$ change every action by $F(q_2, t_2) - F(q_1, t_1)$, the same for all paths, so they give the same motion. A cyclist at \qty{4.0}{m/s} finds the action of the throw \qty{1.20}{J.s} lower. In a lift that speeds up at $A$, a ball falls at $g + A$.
- Forces with no potential enter as $\delta S + \int\sum_j Q_j'\,\delta q_j\,\mathrm{d}t = 0$, which no longer makes one number stationary.
- On a grid of step $\Delta t$ the action becomes the sum $S_\mathrm{d}$. A stationary $S_\mathrm{d}$ gives $m(q_{k+1} - 2q_k + q_{k-1})/\Delta t^2 = -U'(q_k)$, Newton's law on the grid. For a throw the grid points lie on the parabola, and $S_\mathrm{d}$ differs from $S$ by $mg^2T\,\Delta t^2/24$.
- Relaxation moves each point to the place of stationary $S_\mathrm{d}$ with its neighbours held. It finds the throw of ten steps to \qty{9}{mm} in 50 sweeps, but it runs away from the saddle of an oscillator past half a period.
- Read forward, the grid rule is the leapfrog. For an oscillator in steps of \qty{0.02}{s} it keeps the energy within a part in a thousand for \qty{10}{s}, while Euler's rule multiplies it by 7.17.
- A thrown ball filmed at 240 frames a second and tracked to \qty{1}{mm} sits at the bottom of the action to within \qty{0.4}{mm}, for bends of \qty{100}{mm} (simulated readings). The curvature checks only the arithmetic; the place of the bottom tests the principle.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $S$ | the action of a path, $\int\mathcal{L}\,\mathrm{d}t$ | @sec:act-action |
| $a$ | the stretch of the trial paths $z_a$ of a throw | @sec:act-action |
| $\eta$ | the bend of a path, zero at both ends | @sec:act-action |
| $\varepsilon$ | the size of a bend | @sec:act-action |
| $\delta S$ | the first variation of the action | @sec:act-principle |
| $\Delta S_n$ | the change of the action of an oscillator for the bend $\sin(n\pi t/T)$ | @sec:act-minimum |
| $\varepsilon_\hbar$ | the bend that changes the action by $\hbar$ | @sec:act-why |
| $\lambda$ | the multiplier of a constraint | @sec:act-constraints |
| $\mu$ | the mass per length of a chain | @sec:act-constraints |
| $b$ | the scale of a catenary | @sec:act-constraints |
| $F$ | the function whose time derivative is added to $\mathcal{L}$ | @sec:act-constraints |
| $\Delta t$ | the step of a grid in time | @sec:act-numerical |
| $q_k$ | the place at step $k$ of a grid path | @sec:act-numerical |
| $S_\mathrm{d}$ | the discrete action of a grid path | @sec:act-numerical |
| $E_\mathrm{d}$ | the quantity that the leapfrog keeps for an oscillator | @sec:act-numerical |
