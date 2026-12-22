---
title: Summary
---

- A measurement model $Y = f(X_1, \dots, X_N)$ turns the input quantities into the output quantity. Corrections are inputs too, with an estimate and a standard uncertainty, even when the estimate is zero. The model of the phone pendulum has six inputs: $\ell$, $d$, $T$, $\theta_0$, $r_\mathrm{g}^2$ and $C_\mathrm{b}$. Its three correction factors for the size of the phone, the amplitude and the air raise $g$ by 0.65 percent.
- A cause-and-effect diagram finds the sources, in five families: the instrument, the method, the object, the surroundings and the person. Each source enters the model, is removed by the method, is evaluated and shown small, or is named as not evaluated yet. A source below a tenth of $u_\mathrm{c}$ raises it by 0.5 percent, and one sentence with its number is enough for it.
- Each input gets an estimate and a standard uncertainty by a Type A or a Type B evaluation, and the budget table lists them with their type, distribution and degrees of freedom. Before the pencil, the centre of mass rests on a guess of $\pm 10$ mm, $u(d) = \qty{5.77}{mm}$.
- For independent inputs, the squares of the contributions add: $u_\mathrm{c}^2(y) = \sum_i u_i^2(y)$. The rule needs independent inputs and, for a model other than a sum, a model close to linear over a step of $u(x_i)$. Changing one input at a time by its standard uncertainty gives each contribution $u_i(y)$, in the unit of the output. Before the pencil, $g = \qty{9.857}{m/s^2}$ with $u_\mathrm{c} = \qty{0.071}{m/s^2}$, and $d$ holds 97.8 percent of the variance.
- Rank the contributions, not the standard uncertainties of the inputs. Improve the dominant input first: the pencil cuts $u(d)$ to 1.258 mm and $u_\mathrm{c}(g)$ to 0.0187 m/s². After it, halving the contribution of $d$, still the largest, gains 30 percent, and halving that of $r_\mathrm{g}^2$ gains 7 percent. Stop when the target is met, or when the floor of the other inputs makes the next step useless.
- The FG5 absolute gravimeter has fifteen terms that combine to 11 nm/s², about one part in $10^9$. Its two largest terms, the air gap and the electronic phase shift, hold 59 percent of the variance. Its budget covers the instrument only; the site adds the tides, the ocean loading, the air pressure and the height.
- In the simulated lab, five runs of the phone pendulum give $g = \qty{9.808(19)}{m/s^2}$, 0.08 of $u_\mathrm{c}$ from the true value of the simulation. The centre of mass holds 67 percent of the variance and the radius of gyration 18 percent. If $\ell$ and $d$ shared the error of the tape in full, $u_\mathrm{c}$ would grow by 3.5 percent.
- Six misconceptions are to be avoided: uncertainties do not add, and the input with the largest uncertainty need not dominate. A source that cannot be evaluated is not left out but bounded by a judgement, and a known correction is applied however small. More lines do not make a better budget, and improving an input that does not dominate gains little.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $Y$ | the output quantity of a measurement model | @sec:bdg-measurement-model |
| $X_i$ | an input quantity of a measurement model | @sec:bdg-measurement-model |
| $y$ | the estimate of the output quantity $Y$ | @sec:bdg-measurement-model |
| $x_i$ | the estimate of the input quantity $X_i$ | @sec:bdg-measurement-model |
| $f$ | the function of a measurement model | @sec:bdg-measurement-model |
| $\delta_\mathrm{c}$ | the class correction of a tape | @sec:bdg-measurement-model |
| $\ell$ | the length of the thread, from the pivot to the top of the bag | @sec:bdg-measurement-model |
| $d$ | the distance from the top of the bag to the centre of mass | @sec:bdg-measurement-model |
| $L$ | the length of the pendulum, $\ell + d$ | @sec:bdg-measurement-model |
| $r_\mathrm{g}$ | the radius of gyration of the phone about its centre of mass | @sec:bdg-measurement-model |
| $C_\mathrm{b}$ | the correction factor of a pendulum for the buoyancy of the air | @sec:bdg-measurement-model |
| $\rho_\mathrm{a}$ | the density of the air | @sec:bdg-measurement-model |
| $\rho_\mathrm{p}$ | the density of the bob of a pendulum, the phone | @sec:bdg-measurement-model |
| $\omega_\mathrm{max}$ | the peak angular velocity of a swing | @sec:bdg-evaluating |
| $u_\mathrm{c}(y)$ | the combined standard uncertainty of $y$ | @sec:bdg-combining |
| $c_i$ | the change of $y$ per unit change of $x_i$ | @sec:bdg-combining |
| $u_i(y)$ | the contribution of the input $X_i$ to the uncertainty of $y$ | @sec:bdg-combining |
