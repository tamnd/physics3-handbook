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
